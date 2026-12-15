import warnings
from typing import Literal, Sequence, TypeAlias

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes
from matplotlib.colors import LinearSegmentedColormap, to_rgba
from matplotlib.patches import Polygon, Rectangle
from scipy import stats

from .utils.bar import (
    annotate_significance,
    compute_summary,
    set_yaxis,
)

warnings.simplefilter("always")

TestMethod: TypeAlias = Literal[
    "ttest_ind", "ttest_rel", "ttest_1samp", "mannwhitneyu", "external"
]
TestMethodSpec: TypeAlias = Sequence[str]

__all__ = [
    "plot_one_group_bar_figure",
    "plot_one_group_violin_figure",
    "plot_one_group_box_figure",
]


def _is_valid_data(data):
    if isinstance(data, np.ndarray):
        return data.ndim == 2
    if isinstance(data, (list, tuple)):
        for x in data:
            if isinstance(x, np.ndarray):
                if x.ndim != 1:
                    return False
            elif isinstance(x, (list, tuple)):
                if not all(isinstance(i, (int, float, np.floating)) for i in x):
                    return False
            else:
                return False
        return True
    return False


def _add_scatter(
    ax,
    x_pos,
    data,
    color,
    dots_size,
    dots_alpha,
    dots_marker,
):
    """添加散点"""
    ax.scatter(
        x_pos,
        data,
        c=color,
        s=dots_size,
        edgecolors="white",
        linewidths=1,
        alpha=dots_alpha,
        marker=dots_marker,
    )


def _draw_errorbars(
    ax: Axes,
    x_positions: np.ndarray,
    means: list[float],
    error_values: list[float],
    *,
    errorbar_mode: Literal["both", "upper"],
    errorbar_color: str,
    errorbar_elinewidth: float,
    errorbar_capsize: float,
    errorbar_capthick: float,
) -> None:
    if errorbar_mode == "upper":
        lower_err = [0] * len(x_positions)
        ax.errorbar(
            x_positions,
            means,
            yerr=(lower_err, error_values),
            fmt="none",
            color=errorbar_color,
            capsize=0,
            capthick=0,
            elinewidth=errorbar_elinewidth,
        )
        y_upper = [yi + ui for yi, ui in zip(means, error_values)]
        ax.plot(
            x_positions,
            y_upper,
            "_",
            c=errorbar_color,
            markersize=errorbar_capsize * 2,
            mew=errorbar_capthick,
            linestyle="none",
        )
        return

    ax.errorbar(
        x_positions,
        means,
        yerr=error_values,
        fmt="none",
        color=errorbar_color,
        capsize=errorbar_capsize,
        capthick=errorbar_capthick,
        elinewidth=errorbar_elinewidth,
    )


def _perform_stat_test(
    data1=None,
    data2=None,
    popmean=None,
    method="ttest_ind",
):
    """执行统计检验"""
    # 使用字典映射替代多个elif分支，提高可读性和可扩展性
    test_methods = {
        "ttest_ind": lambda: stats.ttest_ind(data1, data2),
        "ttest_rel": lambda: stats.ttest_rel(data1, data2),
        "ttest_1samp": lambda: stats.ttest_1samp(data1, popmean),
        "mannwhitneyu": lambda: stats.mannwhitneyu(
            data1, data2, alternative="two-sided"
        ),
    }

    if method in test_methods:
        stat, p = test_methods[method]()
    else:
        raise ValueError(f"未知统计方法: {method}")
    return stat, p


def _determine_test_modle(
    data, method, p_list=None, popmean=0, p_threshold=0.05, near_threshold=None
):
    comparisons = []
    idx = 0
    # 纳入显著性标记的 p 值上限：若设置了接近显著阈值，则扩大到该阈值；否则仅保留显著
    cutoff = near_threshold if near_threshold is not None else p_threshold
    if method != "ttest_1samp":
        for i in range(len(data)):
            for j in range(i + 1, len(data)):
                if method == "external":
                    if p_list is None:
                        raise ValueError("p_list参数不能为空")
                    p = p_list[idx]
                    idx += 1
                else:
                    _, p = _perform_stat_test(
                        data1=data[i], data2=data[j], method=method
                    )
                if p <= cutoff:
                    comparisons.append((i, j, p))
    else:
        for i in range(len(data)):
            _, p = _perform_stat_test(data1=data[i], popmean=popmean, method=method)
            if p <= cutoff:
                comparisons.append((i, p))
    return comparisons


def _statistics(
    data,
    test_method,
    p_list,
    popmean,
    ax,
    all_values,
    statistical_line_color,
    asterisk_fontsize,
    asterisk_color,
    y_base,
    interval,
    interval_segment_count,
    p_threshold=0.05,
    near_threshold=None,
    near_symbol="#",
    near_fontsize=7,
    near_color="k",
):
    if isinstance(test_method, list):
        if len(test_method) > 2 or (
            len(test_method) == 2 and "ttest_1samp" not in test_method
        ):
            raise ValueError(
                "test_method 最多只能有2个元素。且当元素数量为2时，其中之一必须是 'ttest_1samp'。"
            )

        for method in test_method:
            comparisons = _determine_test_modle(
                data, method, p_list, popmean, p_threshold, near_threshold
            )
            if not comparisons:
                return

            y_max = ax.get_ylim()[1]
            y_base = y_base or np.max(all_values)
            interval = interval or (y_max - np.max(all_values)) / (len(comparisons) + 1)

            color = (
                "b"
                if len(test_method) > 1 and method == "ttest_1samp"
                else asterisk_color
            )

            annotate_significance(
                ax,
                comparisons,
                y_base,
                interval,
                line_color=statistical_line_color,
                star_offset=interval / interval_segment_count,
                fontsize=asterisk_fontsize,
                color=color,
                p_threshold=p_threshold,
                near_threshold=near_threshold,
                near_symbol=near_symbol,
                near_fontsize=near_fontsize,
                near_color=near_color,
            )
    else:
        warnings.warn(
            "请使用列表形式传递 test_method 参数，例如 test_method=['ttest_ind']。字符串形式 test_method='ttest_ind' 将在后续版本中弃用。",
            DeprecationWarning,
            stacklevel=1,
        )
        comparisons = _determine_test_modle(
            data, test_method, p_list, popmean, p_threshold, near_threshold
        )
        if not comparisons:
            return

        y_max = ax.get_ylim()[1]
        y_base = y_base or np.max(all_values)
        interval = interval or (y_max - np.max(all_values)) / (len(comparisons) + 1)

        annotate_significance(
            ax,
            comparisons,
            y_base,
            interval,
            line_color=statistical_line_color,
            star_offset=interval / 5,
            fontsize=asterisk_fontsize,
            color=asterisk_color,
            p_threshold=p_threshold,
            near_threshold=near_threshold,
            near_symbol=near_symbol,
            near_fontsize=near_fontsize,
            near_color=near_color,
        )


def plot_one_group_bar_figure(
    data: np.ndarray | Sequence[Sequence[float] | np.ndarray],
    ax: Axes | None = None,
    labels_name: list[str] | None = None,
    labels_fontsize: float = 12,
    labels_rotation: float = 0,
    colors: list[str] | None = None,
    edgecolor: str | None = None,
    gradient_color: bool = False,
    colors_start: list[str] | None = None,
    colors_end: list[str] | None = None,
    show_dots: bool = True,
    dots_color: list[list[str]] | None = None,
    dots_alpha: float = 0.5,
    dots_size: float = 35,
    dots_markers: list[str] | None = None,
    width: float = 0.5,
    color_alpha: float = 1,
    errorbar_type: str = "sd",
    errorbar_mode: Literal["both", "upper"] = "both",
    errorbar_color: str = "k",
    errorbar_elinewidth: float = 1,
    errorbar_capsize: float = 3,
    errorbar_capthick: float = 1,
    title_name: str = "",
    title_fontsize: float = 12,
    title_pad: float = 10,
    x_label_name: str = "",
    x_label_ha: Literal["center", "right", "left"] = "center",
    x_label_va: Literal[
        "center", "top", "bottom", "baseline", "center_baseline"
    ] = "top",
    x_label_fontsize: float = 12,
    y_label_name: str = "",
    y_label_fontsize: float = 12,
    y_tick_fontsize: float = 8,
    y_tick_rotation: float = 0,
    y_lim: tuple[float, float] | None = None,
    statistic: bool = False,
    test_method: TestMethodSpec | None = None,
    p_list: Sequence[float] | None = None,
    popmean: float = 0,
    statistical_line_color: str = "0.5",
    asterisk_fontsize: float = 10,
    asterisk_color: str = "k",
    p_threshold: float = 0.05,
    near_threshold: float | None = None,
    near_symbol: str = "#",
    near_fontsize: float = 7,
    near_color: str = "k",
    y_base: float | None = None,
    interval: float | None = None,
    interval_segment_count: int = 5,
    ax_bottom_is_0: bool = False,
    y_max_tick_is_1: bool = False,
    math_text: bool = True,
    one_decimal_place: bool = False,
    percentage: bool = False,
) -> Axes:
    """绘制单组柱状图，包含散点、误差条和统计显著性标记。

    Args:
        data (np.ndarray | Sequence[Sequence[float] | np.ndarray]):
            输入数据，可以是二维numpy数组或嵌套序列，每个子序列代表一个柱状图的数据点
        ax (Axes | None, optional):
            matplotlib的坐标轴对象，如果为None则使用当前坐标轴. Defaults to None.
        labels_name (list[str] | None, optional):
            柱状图的标签名称列表. Defaults to None.
        labels_fontsize (float, optional):
            X轴刻度字体大小. Defaults to 12.
        labels_rotation (float, optional):
            X轴刻度旋转角度. Defaults to 0.
        colors (list[str] | None, optional):
            柱状图的颜色列表. Defaults to None.
        edgecolor (str | None, optional):
            柱状图边缘颜色. Defaults to None.
        gradient_color (bool, optional):
            是否使用渐变颜色填充柱状图. Defaults to False.
        colors_start (list[str] | None, optional):
            渐变色的起始颜色列表. Defaults to None.
        colors_end (list[str] | None, optional):
            渐变色的结束颜色列表. Defaults to None.
        show_dots (bool, optional):
            是否显示散点. Defaults to True.
        dots_color (list[list[str]] | None, optional):
            散点的颜色列表. Defaults to None.
        dots_alpha (float, optional):
            散点的透明度. Defaults to 0.5.
        dots_size (float, optional):
            散点的大小. Defaults to 35.
        dots_markers (list[str] | None, optional):
            指定每个散点的标记形状，字符串格式与 matplotlib 的 marker 参数完全一致（如 ["o", "s", "^"]）. Defaults to None.
        width (float, optional):
            柱状图的宽度. Defaults to 0.5.
        color_alpha (float, optional):
            柱状图颜色的透明度. Defaults to 1.
        errorbar_type (str, optional):
            误差条类型，可选 "sd"(标准差) 或 "se"(标准误). Defaults to "sd".
        errorbar_mode (Literal["both", "upper"], optional):
            误差条模式，"both" 显示上下误差条，"upper" 只显示上误差条。Defaults to "both".
        errorbar_color (str, optional):
            误差条颜色. Defaults to "k".
        errorbar_capsize (float, optional):
            误差帽的长度. Defaults to 3.
        errorbar_capthick (float, optional):
            误差帽线条粗细. Defaults to 1.
        errorbar_elinewidth (float, optional):
            误差线宽度. Defaults to 1.
        title_name (str, optional):
            图表标题. Defaults to "".
        title_fontsize (float, optional):
            标题字体大小. Defaults to 12.
        title_pad (float, optional):
            标题与图表的间距. Defaults to 10.
        x_label_name (str, optional):
            X轴标签名称. Defaults to "".
        x_label_ha (Literal["center", "right", "left"], optional):
            X轴标签的水平对齐方式，可选 "center"、"right" 或 "left". Defaults to "center".
        x_label_va (Literal["center", "top", "bottom", "baseline", "center_baseline"], optional):
            X轴标签的垂直对齐方式，可选 "center"、 "top"、 "bottom"、 "baseline" 或 "center_baseline". Defaults to "top".
        x_label_fontsize (float, optional):
            X轴标签字体大小. Defaults to 12.
        y_label_name (str, optional):
            Y轴标签名称. Defaults to "".
        y_label_fontsize (float, optional):
            Y轴标签字体大小. Defaults to 12.
        y_tick_fontsize (float, optional):
            Y轴刻度字体大小. Defaults to 8.
        y_tick_rotation (float, optional):
            Y轴刻度旋转角度. Defaults to 0.
        y_lim (tuple[float, float] | None, optional):
            Y轴的范围限制. Defaults to None.
        statistic (bool, optional):
            是否进行统计显著性分析. Defaults to False.
        test_method (list[str], optional):
            统计检验方法列表，仅支持两种形式：
            1. 长度为1：`["ttest_ind"]`、`["ttest_rel"]`、`["ttest_1samp"]`、
                `["mannwhitneyu"]` 或 `["external"]`。
            2. 长度为2：必须包含 `ttest_1samp`，另一个元素为
                `ttest_ind`、`ttest_rel`、`mannwhitneyu` 或 `external` 之一。
            Defaults to ["ttest_ind"].
        p_list (Sequence[float] | None, optional):
            预计算的p值列表，用于显著性标记. Defaults to None.
        popmean (float, optional):
            单样本t检验的假设均值. Defaults to 0.
        statistical_line_color (str, optional):
            显著性标记线的颜色. Defaults to "0.5".
        asterisk_fontsize (float, optional):
            显著性星号的字体大小. Defaults to 10.
        asterisk_color (str, optional):
            显著性星号的颜色. Defaults to "k".
        p_threshold (float, optional):
            显著性阈值，p 值小于等于该值显示星号. Defaults to 0.05.
        near_threshold (float | None, optional):
            接近显著的 p 值上限，p 值在 (p_threshold, near_threshold] 区间内显示接近显著符号。
            为 None 时不显示接近显著. Defaults to None.
        near_symbol (str, optional):
            接近显著时显示的符号. Defaults to "#".
        near_fontsize (float, optional):
            接近显著符号的字体大小. Defaults to 7.
        near_color (str, optional):
            接近显著符号的颜色. Defaults to "k".
        y_base (float | None, optional):
            显著性连线的起始Y轴位置（高度）。如果为None，则使用内部算法自动计算一个合适的位置。Defaults to None.
        interval (float | None, optional):
            相邻显著性连线之间的垂直距离（Y轴增量）。如果为None，则使用内部算法根据图表范围和比较对数自动计算。Defaults to None.
        ax_bottom_is_0 (bool, optional):
            Y轴是否从0开始. Defaults to False.
        y_max_tick_is_1 (bool, optional):
            Y轴最大刻度是否限制为1. Defaults to False.
        math_text (bool, optional):
            是否将Y轴显示为科学计数法格式. Defaults to True.
        one_decimal_place (bool, optional):
            Y轴刻度是否只保留一位小数. Defaults to False.
        percentage (bool, optional):
            是否将Y轴显示为百分比格式. Defaults to False.

    Raises:
        ValueError: 当data数据格式无效时抛出
        ValueError: 当errorbar_type不是"sd"或"se"时抛出

    Returns:
        Axes: 返回matplotlib的坐标轴对象
    """
    # 处理None值
    if not _is_valid_data(data):
        raise ValueError("无效的 data")
    ax = ax or plt.gca()
    labels_name = labels_name or [str(i) for i in range(len(data))]
    colors = colors or ["gray"] * len(data)
    test_method = test_method or ["ttest_ind"]
    # 统一参数型
    width = float(width)
    color_alpha = float(color_alpha)
    dots_size = float(dots_size)
    title_fontsize = float(title_fontsize)
    title_pad = float(title_pad)
    x_label_fontsize = float(x_label_fontsize)
    labels_fontsize = float(labels_fontsize)
    labels_rotation = float(labels_rotation)
    y_label_fontsize = float(y_label_fontsize)
    y_tick_fontsize = float(y_tick_fontsize)
    y_tick_rotation = float(y_tick_rotation)
    popmean = float(popmean)
    asterisk_fontsize = float(asterisk_fontsize)
    p_threshold = float(p_threshold)
    near_fontsize = float(near_fontsize)
    if near_threshold is not None:
        near_threshold = float(near_threshold)

    x_positions = np.arange(len(labels_name))
    means, sds, ses = [], [], []
    scatter_positions = []
    for i, d in enumerate(data):
        mean, sd, se = compute_summary(np.array(d))
        means.append(mean)
        sds.append(sd)
        ses.append(se)
        # 创建随机数生成器
        rng = np.random.default_rng(seed=42)
        scatter_x = rng.normal(i, 0.1, len(d))
        scatter_positions.append(scatter_x)

    if errorbar_type == "sd":
        error_values = sds
    elif errorbar_type == "se":
        error_values = ses
    else:
        raise ValueError("errorbar_type 只能是 'sd' 或者 'se'")
    if errorbar_mode not in {"both", "upper"}:
        raise ValueError("errorbar_mode 只能是 'both' 或者 'upper'")

    # 绘制柱子
    if gradient_color:
        if colors_start is None:  # 默认颜色
            colors_start = ["#e38a48"] * len(x_positions)  # 左边颜色
        if colors_end is None:  # 默认颜色
            colors_end = ["#4573a5"] * len(x_positions)  # 右边颜色
        for x, h, c1, c2 in zip(x_positions, means, colors_start, colors_end):
            # 生成线性渐变 colormap
            cmap = LinearSegmentedColormap.from_list("grad_cmap", [c1, "white", c2])
            gradient = np.linspace(0, 1, 100).reshape(1, -1)  # 横向渐变
            # 计算渐变矩形位置：跟bar完全对齐
            extent = (float(x - width / 2), float(x + width / 2), 0, h)
            # 叠加渐变矩形（imshow）
            ax.imshow(gradient, aspect="auto", cmap=cmap, extent=extent, zorder=0)
    else:
        ax.bar(
            x_positions,
            means,
            width=width,
            color=colors,
            alpha=color_alpha,
            edgecolor=edgecolor,
        )

    # 绘制误差条
    _draw_errorbars(
        ax,
        x_positions,
        means,
        error_values,
        errorbar_mode=errorbar_mode,
        errorbar_color=errorbar_color,
        errorbar_elinewidth=errorbar_elinewidth,
        errorbar_capsize=errorbar_capsize,
        errorbar_capthick=errorbar_capthick,
    )

    # 绘制散点
    if show_dots:
        if dots_markers is None:
            dots_markers = ["o"] * len(data)
        for i, d in enumerate(data):
            dots_marker = dots_markers[i]
            if dots_color is None:
                _add_scatter(
                    ax,
                    scatter_positions[i],
                    d,
                    ["gray"] * len(d),
                    dots_size,
                    dots_alpha,
                    dots_marker,
                )
            else:
                _add_scatter(
                    ax,
                    scatter_positions[i],
                    d,
                    dots_color[i],
                    dots_size,
                    dots_alpha,
                    dots_marker,
                )

    # 美化
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_title(
        title_name,
        fontsize=title_fontsize,
        pad=float(title_pad),
    )
    # x轴
    ax.set_xlim(np.min(x_positions) - 0.5, np.max(x_positions) + 0.5)
    ax.set_xlabel(x_label_name, fontsize=x_label_fontsize)
    ax.set_xticks(x_positions)
    ax.set_xticklabels(
        labels_name,
        fontsize=labels_fontsize,
        rotation=labels_rotation,
        ha=x_label_ha,
        va=x_label_va,
        rotation_mode="anchor",
    )
    # y轴
    ax.tick_params(
        axis="y",
        labelsize=y_tick_fontsize,
        rotation=y_tick_rotation,
    )
    ax.set_ylabel(y_label_name, fontsize=y_label_fontsize)
    all_values = np.concatenate([np.asarray(x) for x in data]).ravel()
    # 黄金比例量的是「已绘制元素的 y 向包络」而非原始数据极值：
    # 只由误差条与散点决定。柱体从 0 画起，但数据远离 0 时柱底本就在轴范围之外、
    # 会被轴底裁断，因此 0 与柱顶（均值）都不计入包络：均值始终落在 mean±err 之内。
    means_arr = np.asarray(means)
    error_arr = np.asarray(error_values)
    if errorbar_mode == "both":
        lower_bounds = list(means_arr - error_arr)
    else:
        # "upper" 模式未绘制下须，下界由柱顶（均值）决定
        lower_bounds = list(means_arr)
    upper_bounds = list(means_arr + error_arr)
    if show_dots:
        lower_bounds.append(float(all_values.min()))
        upper_bounds.append(float(all_values.max()))
    ink_envelope = np.array([min(lower_bounds), max(upper_bounds)])
    set_yaxis(
        ax,
        ink_envelope,
        y_lim=y_lim,
        ax_bottom_is_0=ax_bottom_is_0,
        y_max_tick_is_1=y_max_tick_is_1,
        math_text=math_text,
        one_decimal_place=one_decimal_place,
        percentage=percentage,
    )

    # 添加统计显著性标记
    if statistic:
        # _statistics 仅用 all_values 的最大值确定 y_base 与 interval。
        # 不画散点时数据极值可能超出新轴范围，需以可见内容顶部为基准，避免标注被画出轴外。
        stats_values = all_values
        visible_top = float(ink_envelope[1])
        if not show_dots and float(all_values.max()) > visible_top:
            stats_values = np.array([visible_top])
        _statistics(
            data,
            test_method,
            p_list,
            popmean,
            ax,
            stats_values,
            statistical_line_color,
            asterisk_fontsize,
            asterisk_color,
            y_base,
            interval,
            interval_segment_count,
            p_threshold,
            near_threshold,
            near_symbol,
            near_fontsize,
            near_color,
        )
    return ax


def plot_one_group_box_figure(
    data: np.ndarray | Sequence[Sequence[float] | np.ndarray],
    ax: Axes | None = None,
    labels_name: list[str] | None = None,
    labels_fontsize: float = 12,
    labels_rotation: float = 0,
    colors: list[str] | None = None,
    color_alpha: float = 1,
    gradient_color: bool = False,
    colors_start: list[str] | None = None,
    colors_end: list[str] | None = None,
    show_mean: bool = False,
    mean_marker_size: float = 6,
    show_fliers: bool = True,
    flier_marker: str = "o",
    flier_size: float = 20,
    flier_alpha: float = 0.5,
    show_dots: bool = True,
    dots_color: list[list[str]] | None = None,
    dots_alpha: float = 0.5,
    dots_size: float = 35,
    dots_markers: list[str] | None = None,
    width: float = 0.5,
    whisker_range: float = 1.5,
    box_linewidth: float = 1.2,
    median_linewidth: float = 1.5,
    title_name: str = "",
    title_fontsize: float = 12,
    title_pad: float = 10,
    x_label_name: str = "",
    x_label_ha: Literal["center", "right", "left"] = "center",
    x_label_va: Literal[
        "center", "top", "bottom", "baseline", "center_baseline"
    ] = "top",
    x_label_fontsize: float = 12,
    y_label_name: str = "",
    y_label_fontsize: float = 12,
    y_tick_fontsize: float = 8,
    y_tick_rotation: float = 0,
    y_lim: tuple[float, float] | None = None,
    statistic: bool = False,
    test_method: TestMethodSpec | None = None,
    p_list: Sequence[float] | None = None,
    popmean: float = 0,
    statistical_line_color: str = "0.5",
    asterisk_fontsize: float = 10,
    asterisk_color: str = "k",
    p_threshold: float = 0.05,
    near_threshold: float | None = None,
    near_symbol: str = "#",
    near_fontsize: float = 7,
    near_color: str = "k",
    y_base: float | None = None,
    interval: float | None = None,
    interval_segment_count: int = 5,
    ax_bottom_is_0: bool = False,
    y_max_tick_is_1: bool = False,
    math_text: bool = True,
    one_decimal_place: bool = False,
    percentage: bool = False,
) -> Axes:
    """绘制单组箱型图，展示四分位线、中位线，包含散点和统计显著性标记。

    Args:
        data (np.ndarray | Sequence[Sequence[float] | np.ndarray]):
            输入数据，可以是二维numpy数组或嵌套序列，每个子序列代表一个箱型图的数据点
        ax (Axes | None, optional):
            matplotlib的坐标轴对象，如果为None则使用当前坐标轴. Defaults to None.
        labels_name (list[str] | None, optional):
            箱型图的标签名称列表. Defaults to None.
        labels_fontsize (float, optional):
            X轴刻度字体大小. Defaults to 12.
        labels_rotation (float, optional):
            X轴刻度旋转角度. Defaults to 0.
        colors (list[str] | None, optional):
            箱型图的颜色列表. Defaults to None.
        color_alpha (float, optional):
            箱型图颜色的透明度. Defaults to 1.
        gradient_color (bool, optional):
            是否使用渐变颜色填充箱型图. Defaults to False.
        colors_start (list[str] | None, optional):
            渐变色的起始颜色列表. Defaults to None.
        colors_end (list[str] | None, optional):
            渐变色的结束颜色列表. Defaults to None.
        show_mean (bool, optional):
            是否显示均值标记（菱形）. Defaults to False.
        mean_marker_size (float, optional):
            均值标记（菱形）的大小. Defaults to 6.
        show_fliers (bool, optional):
            是否显示离群值点. Defaults to True.
        flier_marker (str, optional):
            离群值标记形状. Defaults to "o".
        flier_size (float, optional):
            离群值标记大小. Defaults to 20.
        flier_alpha (float, optional):
            离群值标记透明度. Defaults to 0.5.
        show_dots (bool, optional):
            是否显示散点. Defaults to True.
        dots_color (list[list[str]] | None, optional):
            散点的颜色列表. Defaults to None.
        dots_alpha (float, optional):
            散点的透明度. Defaults to 0.5.
        dots_size (float, optional):
            散点的大小. Defaults to 35.
        dots_markers (list[str] | None, optional):
            指定每个散点的标记形状，字符串格式与 matplotlib 的 marker 参数完全一致（如 ["o", "s", "^"]）. Defaults to None.
        width (float, optional):
            箱型图的宽度. Defaults to 0.5.
        whisker_range (float, optional):
            须线的范围，以IQR的倍数表示（常用 1.5 或 3.0）. Defaults to 1.5.
        box_linewidth (float, optional):
            箱体边框线宽. Defaults to 1.2.
        median_linewidth (float, optional):
            中位线线宽. Defaults to 1.5.
        title_name (str, optional):
            图表标题. Defaults to "".
        title_fontsize (float, optional):
            标题字体大小. Defaults to 12.
        title_pad (float, optional):
            标题与图表的间距. Defaults to 10.
        x_label_name (str, optional):
            X轴标签名称. Defaults to "".
        x_label_ha (Literal["center", "right", "left"], optional):
            X轴标签的水平对齐方式，可选 "center"、"right" 或 "left". Defaults to "center".
        x_label_va (Literal["center", "top", "bottom", "baseline", "center_baseline"], optional):
            X轴标签的垂直对齐方式，可选 "center"、 "top"、 "bottom"、 "baseline" 或 "center_baseline". Defaults to "top".
        x_label_fontsize (float, optional):
            X轴标签字体大小. Defaults to 12.
        y_label_name (str, optional):
            Y轴标签名称. Defaults to "".
        y_label_fontsize (float, optional):
            Y轴标签字体大小. Defaults to 12.
        y_tick_fontsize (float, optional):
            Y轴刻度字体大小. Defaults to 8.
        y_tick_rotation (float, optional):
            Y轴刻度旋转角度. Defaults to 0.
        y_lim (tuple[float, float] | None, optional):
            Y轴的范围限制. Defaults to None.
        statistic (bool, optional):
            是否进行统计显著性分析. Defaults to False.
        test_method (list[str], optional):
            统计检验方法列表，仅支持两种形式：
            1. 长度为1：`["ttest_ind"]`、`["ttest_rel"]`、`["ttest_1samp"]`、
                `["mannwhitneyu"]` 或 `["external"]`。
            2. 长度为2：必须包含 `ttest_1samp`，另一个元素为
                `ttest_ind`、`ttest_rel`、`mannwhitneyu` 或 `external` 之一。
            Defaults to ["ttest_ind"].
        p_list (Sequence[float] | None, optional):
            预计算的p值列表，用于显著性标记. Defaults to None.
        popmean (float, optional):
            单样本t检验的假设均值. Defaults to 0.
        statistical_line_color (str, optional):
            显著性标记线的颜色. Defaults to "0.5".
        asterisk_fontsize (float, optional):
            显著性星号的字体大小. Defaults to 10.
        asterisk_color (str, optional):
            显著性星号的颜色. Defaults to "k".
        p_threshold (float, optional):
            显著性阈值，p 值小于等于该值显示星号. Defaults to 0.05.
        near_threshold (float | None, optional):
            接近显著的 p 值上限，p 值在 (p_threshold, near_threshold] 区间内显示接近显著符号。
            为 None 时不显示接近显著. Defaults to None.
        near_symbol (str, optional):
            接近显著时显示的符号. Defaults to "#".
        near_fontsize (float, optional):
            接近显著符号的字体大小. Defaults to 7.
        near_color (str, optional):
            接近显著符号的颜色. Defaults to "k".
        y_base (float | None, optional):
            显著性连线的起始Y轴位置（高度）。如果为None，则使用内部算法自动计算一个合适的位置。Defaults to None.
        interval (float | None, optional):
            相邻显著性连线之间的垂直距离（Y轴增量）。如果为None，则使用内部算法根据图表范围和比较对数自动计算。Defaults to None.
        ax_bottom_is_0 (bool, optional):
            Y轴是否从0开始. Defaults to False.
        y_max_tick_is_1 (bool, optional):
            Y轴最大刻度是否限制为1. Defaults to False.
        math_text (bool, optional):
            是否将Y轴显示为科学计数法格式. Defaults to True.
        one_decimal_place (bool, optional):
            Y轴刻度是否只保留一位小数. Defaults to False.
        percentage (bool, optional):
            是否将Y轴显示为百分比格式. Defaults to False.

    Raises:
        ValueError: 当data数据格式无效时抛出

    Returns:
        Axes: 返回matplotlib的坐标轴对象
    """
    if not _is_valid_data(data):
        raise ValueError("无效的 data")
    ax = ax or plt.gca()
    labels_name = labels_name or [str(i) for i in range(len(data))]
    colors = colors or ["gray"] * len(data)
    test_method = test_method or ["ttest_ind"]
    # 统一参数型
    width = float(width)
    color_alpha = float(color_alpha)
    dots_size = float(dots_size)
    title_fontsize = float(title_fontsize)
    title_pad = float(title_pad)
    x_label_fontsize = float(x_label_fontsize)
    labels_fontsize = float(labels_fontsize)
    labels_rotation = float(labels_rotation)
    y_label_fontsize = float(y_label_fontsize)
    y_tick_fontsize = float(y_tick_fontsize)
    y_tick_rotation = float(y_tick_rotation)
    popmean = float(popmean)
    asterisk_fontsize = float(asterisk_fontsize)
    p_threshold = float(p_threshold)
    near_fontsize = float(near_fontsize)
    if near_threshold is not None:
        near_threshold = float(near_threshold)
    whisker_range = float(whisker_range)

    x_positions = np.arange(len(labels_name))

    def _compute_box_stats(d):
        """计算箱型图统计数据，同时返回每个数据点是否为离群值的布尔标签"""
        d = np.asarray(d)
        q1 = np.percentile(d, 25)
        q3 = np.percentile(d, 75)
        median = np.median(d)
        iqr = q3 - q1
        lower_whisker = q1 - whisker_range * iqr
        upper_whisker = q3 + whisker_range * iqr
        # 实际须线端点：数据中最接近须线边界的值
        lower_whisker_end = (
            np.min(d[d >= lower_whisker]) if np.any(d >= lower_whisker) else np.min(d)
        )
        upper_whisker_end = (
            np.max(d[d <= upper_whisker]) if np.any(d <= upper_whisker) else np.max(d)
        )
        is_flier = (d < lower_whisker) | (d > upper_whisker)
        return q1, q3, median, iqr, lower_whisker_end, upper_whisker_end, is_flier

    # 收集所有数据用于y轴范围
    all_values_flat = np.concatenate([np.asarray(x).ravel() for x in data])

    # 预计算所有组的箱型图统计（含离群值标签），供后续散点过滤使用
    box_stats = [_compute_box_stats(d) for d in data]

    # 绘制每个箱型图
    for i, d in enumerate(data):
        q1, q3, median, _, low_w, up_w, is_flier = box_stats[i]
        fliers = np.asarray(d)[is_flier]

        if gradient_color:
            if colors_start is None:
                colors_start = ["#e38a48"] * len(data)
            if colors_end is None:
                colors_end = ["#4573a5"] * len(data)
            c1 = colors_start[i]
            c2 = colors_end[i]
        else:
            c1 = c2 = colors[i]

        # --- 绘制箱体（梯度或纯色） ---
        box_left = i - width / 2
        box_right = i + width / 2

        if gradient_color:
            # 横向渐变图像
            grad_width = 200
            grad_height = 300
            gradient_arr = np.linspace(0, 1, grad_width)
            cmap = LinearSegmentedColormap.from_list("grad_cmap", [c1, "white", c2])
            gradient_rgb = plt.get_cmap(cmap)(gradient_arr)[..., :3]
            gradient_img = np.tile(gradient_rgb, (grad_height, 1, 1))

            im = ax.imshow(
                gradient_img,
                extent=(float(box_left), float(box_right), float(q1), float(q3)),
                origin="lower",
                aspect="auto",
                zorder=1,
            )
            # 箱体边框
            ax.add_patch(
                Rectangle(
                    (float(box_left), float(q1)),
                    width,
                    float(q3 - q1),
                    facecolor="none",
                    edgecolor="black",
                    linewidth=float(box_linewidth),
                    zorder=2,
                )
            )
            im.set_clip_path(
                Rectangle(
                    (float(box_left), float(q1)),
                    width,
                    float(q3 - q1),
                    transform=ax.transData,
                )
            )
        else:
            ax.add_patch(
                Rectangle(
                    (float(box_left), float(q1)),
                    width,
                    float(q3 - q1),
                    facecolor=c1,
                    alpha=color_alpha,
                    edgecolor="black",
                    linewidth=float(box_linewidth),
                    zorder=1,
                )
            )

        # --- 中位线 ---
        ax.plot(
            [box_left, box_right],
            [median, median],
            color="black",
            linewidth=median_linewidth,
            zorder=3,
        )

        # --- 须线 ---
        # 下须线
        ax.plot(
            [i, i],
            [low_w, q1],
            color="black",
            linewidth=box_linewidth,
            zorder=2,
        )
        # 下须线横线
        ax.plot(
            [i - width / 4, i + width / 4],
            [low_w, low_w],
            color="black",
            linewidth=box_linewidth,
            zorder=2,
        )
        # 上须线
        ax.plot(
            [i, i],
            [q3, up_w],
            color="black",
            linewidth=box_linewidth,
            zorder=2,
        )
        # 上须线横线
        ax.plot(
            [i - width / 4, i + width / 4],
            [up_w, up_w],
            color="black",
            linewidth=box_linewidth,
            zorder=2,
        )

        # --- 均值标记 ---
        if show_mean:
            mean_val = np.mean(d)
            ax.plot(
                i,
                mean_val,
                "D",
                color="white",
                markersize=mean_marker_size,
                markeredgecolor="black",
                markeredgewidth=1,
                zorder=4,
            )

        # --- 离群值 ---
        if show_fliers and len(fliers) > 0:
            rng = np.random.default_rng(seed=42)
            flier_x = rng.normal(i, width / 10, len(fliers))
            ax.scatter(
                flier_x,
                fliers,
                marker=flier_marker,
                s=flier_size,
                facecolors="none",
                edgecolors="black",
                alpha=flier_alpha,
                linewidths=0.8,
                zorder=2,
            )

    # --- 绘制散点 ---
    if show_dots:
        rng = np.random.default_rng(seed=42)
        if dots_markers is None:
            dots_markers = ["o"] * len(data)
        for i, d in enumerate(data):
            d_arr = np.asarray(d)
            _, _, _, _, _, _, is_flier = box_stats[i]

            # 若用户同时要求显示离群值，则散点只画非离群值部分，避免重复绘制
            if show_fliers:
                mask = ~is_flier
                if not np.any(mask):
                    continue  # 全部是离群值，无需画散点
                d_arr = d_arr[mask]
            else:
                mask = slice(None)  # 全选

            scatter_x = rng.normal(i, 0.1, len(d_arr))
            dots_marker = dots_markers[i]
            if dots_color is None:
                _add_scatter(
                    ax,
                    scatter_x,
                    d_arr,
                    ["gray"] * len(d_arr),
                    dots_size,
                    dots_alpha,
                    dots_marker,
                )
            else:
                # 同步过滤自定义颜色列表，保持颜色与数据点一一对应
                filtered_colors = np.asarray(dots_color[i])[mask]
                _add_scatter(
                    ax,
                    scatter_x,
                    d_arr,
                    filtered_colors.tolist(),
                    dots_size,
                    dots_alpha,
                    dots_marker,
                )

    # --- 美化 ---
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_title(
        title_name,
        fontsize=title_fontsize,
        pad=float(title_pad),
    )
    # x轴
    ax.set_xlim(np.min(x_positions) - 0.5, np.max(x_positions) + 0.5)
    ax.set_xlabel(x_label_name, fontsize=x_label_fontsize)
    ax.set_xticks(x_positions)
    ax.set_xticklabels(
        labels_name,
        fontsize=labels_fontsize,
        rotation=labels_rotation,
        ha=x_label_ha,
        va=x_label_va,
        rotation_mode="anchor",
    )
    # y轴
    ax.tick_params(
        axis="y",
        labelsize=y_tick_fontsize,
        rotation=y_tick_rotation,
    )
    ax.set_ylabel(y_label_name, fontsize=y_label_fontsize)
    # 黄金比例量的是「已绘制元素的 y 向包络」而非原始数据极值：
    # 箱体/中位线必在须线范围内，故以须线端点为基础；
    # 均值标记可能超出须线，离群值与散点则按各自是否真正绘制决定是否计入。
    lower_bounds, upper_bounds = [], []
    for i, d in enumerate(data):
        _, _, _, _, low_w, up_w, is_flier = box_stats[i]
        lower_bounds.append(low_w)
        upper_bounds.append(up_w)
        if show_mean:
            mean_val = float(np.mean(d))
            lower_bounds.append(mean_val)
            upper_bounds.append(mean_val)
        if show_fliers:
            fliers = np.asarray(d)[is_flier]
            if len(fliers) > 0:
                lower_bounds.append(float(fliers.min()))
                upper_bounds.append(float(fliers.max()))
        elif show_dots:
            # 未单独绘制离群值时，散点包含全部数据点（含离群值）
            lower_bounds.append(float(np.min(d)))
            upper_bounds.append(float(np.max(d)))
    ink_envelope = np.array([min(lower_bounds), max(upper_bounds)])
    set_yaxis(
        ax,
        ink_envelope,
        y_lim=y_lim,
        ax_bottom_is_0=ax_bottom_is_0,
        y_max_tick_is_1=y_max_tick_is_1,
        math_text=math_text,
        one_decimal_place=one_decimal_place,
        percentage=percentage,
    )

    # --- 添加统计显著性标记 ---
    if statistic:
        # _statistics 仅用 all_values 的最大值确定 y_base 与 interval。
        # 离群值与散点都不绘制时数据极值可能超出新轴范围，需以可见内容顶部为基准。
        stats_values = all_values_flat
        visible_top = float(ink_envelope[1])
        if float(all_values_flat.max()) > visible_top:
            stats_values = np.array([visible_top])
        _statistics(
            data,
            test_method,
            p_list,
            popmean,
            ax,
            stats_values,
            statistical_line_color,
            asterisk_fontsize,
            asterisk_color,
            y_base,
            interval,
            interval_segment_count,
            p_threshold,
            near_threshold,
            near_symbol,
            near_fontsize,
            near_color,
        )
    return ax


def plot_one_group_violin_figure(
    data: np.ndarray | Sequence[Sequence[float] | np.ndarray],
    ax: Axes | None = None,
    labels_name: list[str] | None = None,
    labels_fontsize: float = 12,
    labels_rotation: float = 0,
    width: float = 0.8,
    colors: list[str] | None = None,
    color_alpha: float = 1,
    gradient_color: bool = False,
    colors_start: list[str] | None = None,
    colors_end: list[str] | None = None,
    show_dots: bool = True,
    dots_color: list[list[str]] | None = None,
    dots_size: float = 35,
    dots_alpha: float = 0.5,
    dots_markers: list[str] | None = None,
    title_name: str = "",
    title_fontsize: float = 12,
    title_pad: float = 10,
    x_label_name: str = "",
    x_label_ha: Literal["center", "right", "left"] = "center",
    x_label_va: Literal[
        "center", "top", "bottom", "baseline", "center_baseline"
    ] = "top",
    x_label_fontsize: float = 12,
    y_label_name: str = "",
    y_label_fontsize: float = 12,
    y_tick_fontsize: float = 8,
    y_tick_rotation: float = 0,
    y_lim: tuple[float, float] | None = None,
    statistic: bool = False,
    test_method: TestMethodSpec | None = None,
    popmean: float = 0,
    p_list: Sequence[float] | None = None,
    statistical_line_color: str = "0.5",
    asterisk_fontsize: float = 10,
    asterisk_color: str = "k",
    p_threshold: float = 0.05,
    near_threshold: float | None = None,
    near_symbol: str = "#",
    near_fontsize: float = 7,
    near_color: str = "k",
    y_base: float | None = None,
    interval: float | None = None,
    interval_segment_count: int = 5,
    ax_bottom_is_0: bool = False,
    y_max_tick_is_1: bool = False,
    math_text: bool = True,
    one_decimal_place: bool = False,
    percentage: bool = False,
) -> Axes:
    """绘制单组小提琴图，可选散点叠加、渐变填色和统计显著性标注。具有白色均值点和白色中位线。

    Args:
        data (np.ndarray | Sequence[Sequence[float] | np.ndarray]):
            输入数据，可以是二维numpy数组或嵌套序列，每个子序列代表一个小提琴的数据点
        ax (Axes | None, optional):
            matplotlib的坐标轴对象，如果为None则使用当前坐标轴. Defaults to None.
        labels_name (list[str] | None, optional):
            小提琴图的标签名称列表. Defaults to None.
        labels_fontsize (float, optional):
            X轴刻度字体大小. Defaults to 12.
        labels_rotation (float, optional):
            X轴刻度旋转角度. Defaults to 0.
        width (float, optional):
            小提琴图的宽度. Defaults to 0.8.
        colors (list[str] | None, optional):
            小提琴图的颜色列表. Defaults to None.
        color_alpha (float, optional):
            小提琴图颜色的透明度. Defaults to 1.
        gradient_color (bool, optional):
            是否使用渐变颜色填充小提琴图. Defaults to False.
        colors_start (list[str] | None, optional):
            渐变色的起始颜色列表. Defaults to None.
        colors_end (list[str] | None, optional):
            渐变色的结束颜色列表. Defaults to None.
        show_dots (bool, optional):
            是否显示散点. Defaults to True.
        dots_color (list[list[str]] | None, optional):
            散点的颜色列表. Defaults to None.
        dots_size (float, optional):
            散点的大小. Defaults to 35.
        dots_alpha (float, optional):
            散点的透明度. Defaults to 0.5.
        dots_markers (list[str] | None, optional):
            指定每个散点的标记形状，字符串格式与 matplotlib 的 marker 参数完全一致（如 ["o", "s", "^"]）. Defaults to None.
        title_name (str, optional):
            图表标题. Defaults to "".
        title_fontsize (float, optional):
            标题字体大小. Defaults to 12.
        title_pad (float, optional):
            标题与图表的间距. Defaults to 10.
        x_label_name (str, optional):
            X轴标签名称. Defaults to "".
        x_label_ha (Literal["center", "right", "left"], optional):
            X轴标签的水平对齐方式，可选 "center"、"right" 或 "left". Defaults to "center".
        x_label_va (Literal["center", "top", "bottom", "baseline", "center_baseline"], optional):
            X轴标签的垂直对齐方式，可选 "center"、 "top"、 "bottom"、 "baseline" 或 "center_baseline". Defaults to "top".
        x_label_fontsize (float, optional):
            X轴标签字体大小. Defaults to 12.
        y_label_name (str, optional):
            Y轴标签名称. Defaults to "".
        y_label_fontsize (float, optional):
            Y轴标签字体大小. Defaults to 12.
        y_tick_fontsize (float, optional):
            Y轴刻度字体大小. Defaults to 8.
        y_tick_rotation (float, optional):
            Y轴刻度旋转角度. Defaults to 0.
        y_lim (tuple[float, float] | None, optional):
            Y轴的范围限制. Defaults to None.
        statistic (bool, optional):
            是否进行统计显著性分析. Defaults to False.
        test_method (list[str], optional):
            统计检验方法列表，仅支持两种形式：
            1. 长度为1：`["ttest_ind"]`、`["ttest_rel"]`、`["ttest_1samp"]`、
                `["mannwhitneyu"]` 或 `["external"]`。
            2. 长度为2：必须包含 `ttest_1samp`，另一个元素为
                `ttest_ind`、`ttest_rel`、`mannwhitneyu` 或 `external` 之一。
            Defaults to ["ttest_ind"].
        popmean (float, optional):
            单样本t检验的假设均值. Defaults to 0.
        p_list (Sequence[float] | None, optional):
            预计算的p值列表，用于显著性标记. Defaults to None.
        statistical_line_color (str, optional):
            显著性标记线的颜色. Defaults to "0.5".
        asterisk_fontsize (float, optional):
            显著性星号的字体大小. Defaults to 10.
        asterisk_color (str, optional):
            显著性星号的颜色. Defaults to "k".
        p_threshold (float, optional):
            显著性阈值，p 值小于等于该值显示星号. Defaults to 0.05.
        near_threshold (float | None, optional):
            接近显著的 p 值上限，p 值在 (p_threshold, near_threshold] 区间内显示接近显著符号。
            为 None 时不显示接近显著. Defaults to None.
        near_symbol (str, optional):
            接近显著时显示的符号. Defaults to "#".
        near_fontsize (float, optional):
            接近显著符号的字体大小. Defaults to 7.
        near_color (str, optional):
            接近显著符号的颜色. Defaults to "k".
        y_base (float | None, optional):
            显著性连线的起始Y轴位置（高度）。如果为None，则使用内部算法自动计算一个合适的位置。Defaults to None.
        interval (float | None, optional):
            相邻显著性连线之间的垂直距离（Y轴增量）。如果为None，则使用内部算法根据图表范围和比较对数自动计算。Defaults to None.
        ax_bottom_is_0 (bool, optional):
            Y轴是否从0开始. Defaults to False.
        y_max_tick_is_1 (bool, optional):
            Y轴最大刻度是否限制为1. Defaults to False.
        math_text (bool, optional):
            是否将Y轴显示为科学计数法格式. Defaults to True.
        one_decimal_place (bool, optional):
            Y轴刻度是否只保留一位小数. Defaults to False.
        percentage (bool, optional):
            是否将Y轴显示为百分比格式. Defaults to False.

    Raises:
        ValueError: 当data数据格式无效时抛出

    Returns:
        Axes: 返回matplotlib的坐标轴对象
    """
    # 处理None值
    if not _is_valid_data(data):
        raise ValueError("无效的 data")
    ax = ax or plt.gca()
    labels_name = labels_name or [str(i) for i in range(len(data))]
    colors = colors or ["gray"] * len(data)
    test_method = test_method or ["ttest_ind"]
    # 统一参数型
    width = float(width)
    color_alpha = float(color_alpha)
    dots_size = float(dots_size)
    title_fontsize = float(title_fontsize)
    title_pad = float(title_pad)
    x_label_fontsize = float(x_label_fontsize)
    labels_fontsize = float(labels_fontsize)
    labels_rotation = float(labels_rotation)
    y_label_fontsize = float(y_label_fontsize)
    y_tick_fontsize = float(y_tick_fontsize)
    y_tick_rotation = float(y_tick_rotation)
    popmean = float(popmean)
    asterisk_fontsize = float(asterisk_fontsize)
    p_threshold = float(p_threshold)
    near_fontsize = float(near_fontsize)
    if near_threshold is not None:
        near_threshold = float(near_threshold)

    def _draw_gradient_violin(ax, data, pos, width, c1, c2, color_alpha):
        # KDE估计
        kde = stats.gaussian_kde(data)
        buffer = (max(data) - min(data)) / 5
        y = np.linspace(min(data) - buffer, max(data) + buffer, 300)
        ymax = max(data) + buffer
        ymin = min(data) - buffer
        density = kde(y)
        density = density / density.max() * (width / 2)  # 控制violin宽度
        # violin左右边界
        x_left = pos - density
        x_right = pos + density
        # 组合封闭边界
        verts = np.concatenate(
            [np.stack([x_left, y], axis=1), np.stack([x_right[::-1], y[::-1]], axis=1)]
        )
        # 构建渐变图像
        grad_width = 200
        grad_height = 300
        gradient = np.linspace(0, 1, grad_width)
        if c1 == c2:
            rgba = to_rgba(c1, alpha=color_alpha)
            cmap = LinearSegmentedColormap.from_list("cmap", [rgba, rgba])
            gradient_rgb = plt.get_cmap(cmap)(gradient)
        else:
            cmap = LinearSegmentedColormap.from_list("cmap", [c1, "white", c2])
            gradient_rgb = plt.get_cmap(cmap)(gradient)[..., :3]
        gradient_img = np.tile(gradient_rgb, (grad_height, 1, 1))
        # 显示图像并裁剪成violin形状
        im = ax.imshow(
            gradient_img,
            extent=(
                float(pos - width / 2),
                float(pos + width / 2),
                float(y.min()),
                float(y.max()),
            ),
            origin="lower",
            aspect="auto",
            zorder=1,
        )
        # 添加边界线并作为clip
        poly = Polygon(
            verts,
            closed=True,
            facecolor="none",
            edgecolor="black",
            linewidth=1.2,
            zorder=2,
        )
        ax.add_patch(poly)
        im.set_clip_path(poly)
        # 添加 box 元素
        q1 = np.percentile(data, 25)
        q3 = np.percentile(data, 75)
        median = np.median(data)
        mean = np.mean(data)
        # 添加 IQR box（黑色矩形）
        ax.add_patch(
            Rectangle(
                (pos - width / 16, q1),  # 左下角坐标
                float(width / 8),  # 宽度
                q3 - q1,  # 高度
                facecolor="black",
                alpha=0.7,
            )
        )
        # 添加白色均值点
        ax.plot(
            pos,
            mean,
            "D",
            color="white",
            markersize=5,
            markeredgecolor="black",
            markeredgewidth=1,
            zorder=3,
        )
        # 添加白色中位数线
        ax.plot(
            [pos - width / 16, pos + width / 16],
            [median, median],
            color="white",
            linewidth=1,
            zorder=3,
        )
        return ymax, ymin

    ymax_lst, ymin_lst = [], []
    for i, d in enumerate(data):
        if gradient_color:
            if colors_start is None:
                colors_start = ["#e38a48"] * len(data)
            if colors_end is None:  # 默认颜色
                colors_end = ["#4573a5"] * len(data)
            c1 = colors_start[i]
            c2 = colors_end[i]
        else:
            c1 = c2 = colors[i]
        ymax, ymin = _draw_gradient_violin(ax, d, i, width, c1, c2, color_alpha)

        ymax_lst.append(ymax)
        ymin_lst.append(ymin)
    ymax = max(ymax_lst)
    ymin = min(ymin_lst)

    # 绘制散点（复用现有函数）
    if show_dots:
        # 创建随机数生成器
        rng = np.random.default_rng(seed=42)
        scatter_positions = [rng.normal(i, 0.1, len(d)) for i, d in enumerate(data)]
        if dots_markers is None:
            dots_markers = ["o"] * len(data)
        for i, d in enumerate(data):
            dots_marker = dots_markers[i]
            if dots_color is None:
                _add_scatter(
                    ax,
                    scatter_positions[i],
                    d,
                    ["gray"] * len(d),
                    dots_size,
                    dots_alpha,
                    dots_marker,
                )
            else:
                _add_scatter(
                    ax,
                    scatter_positions[i],
                    d,
                    dots_color[i],
                    dots_size,
                    dots_alpha,
                    dots_marker,
                )

    # 美化
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_title(title_name, fontsize=title_fontsize, pad=title_pad)
    # x轴
    ax.set_xlim(-0.5, len(data) - 0.5)
    ax.set_xlabel(x_label_name, fontsize=x_label_fontsize)
    ax.set_xticks(np.arange(len(data)))
    ax.set_xticklabels(
        labels_name,
        fontsize=labels_fontsize,
        rotation=labels_rotation,
        ha=x_label_ha,
        va=x_label_va,
        rotation_mode="anchor",
    )
    # y轴
    ax.tick_params(
        axis="y",
        labelsize=y_tick_fontsize,
        rotation=y_tick_rotation,
    )
    ax.set_ylabel(y_label_name, fontsize=y_label_fontsize)
    all_values = [ymin, ymax]
    set_yaxis(
        ax,
        all_values,
        y_lim=y_lim,
        ax_bottom_is_0=ax_bottom_is_0,
        y_max_tick_is_1=y_max_tick_is_1,
        math_text=math_text,
        one_decimal_place=one_decimal_place,
        percentage=percentage,
    )

    # 添加统计标记（复用现有函数）
    if statistic:
        _statistics(
            data,
            test_method,
            p_list,
            popmean,
            ax,
            all_values,
            statistical_line_color,
            asterisk_fontsize,
            asterisk_color,
            y_base,
            interval,
            interval_segment_count,
            p_threshold,
            near_threshold,
            near_symbol,
            near_fontsize,
            near_color,
        )

    return ax

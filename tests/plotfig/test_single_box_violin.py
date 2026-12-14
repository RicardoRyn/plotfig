import matplotlib.pyplot as plt
import numpy as np
import pytest

from plotfig import plot_one_group_box_figure, plot_one_group_violin_figure

GOLDEN_RATIO = 1 / ((1 + 5**0.5) / 2)  # 1/φ ≈ 0.618


def _box_whiskers(d, whisker_range=1.5):
    """与 single_bar._compute_box_stats 相同的须线/离群值计算"""
    d = np.asarray(d)
    q1 = np.percentile(d, 25)
    q3 = np.percentile(d, 75)
    iqr = q3 - q1
    lower_whisker = q1 - whisker_range * iqr
    upper_whisker = q3 + whisker_range * iqr
    low_w = np.min(d[d >= lower_whisker]) if np.any(d >= lower_whisker) else np.min(d)
    up_w = np.max(d[d <= upper_whisker]) if np.any(d <= upper_whisker) else np.max(d)
    is_flier = (d < lower_whisker) | (d > upper_whisker)
    return low_w, up_w, is_flier


def _violin_envelope(data):
    """小提琴本体的 y 向范围：数据极值外加 (max-min)/5 的 buffer"""
    lows, highs = [], []
    for d in data:
        d = np.asarray(d)
        buffer = (d.max() - d.min()) / 5
        lows.append(d.min() - buffer)
        highs.append(d.max() + buffer)
    return min(lows), max(highs)


class TestPlotSingleBoxFigureGoldenRatioEnvelope:
    """箱型图的 y 轴黄金比例应量「已绘制元素的 y 向包络」"""

    def setup_method(self):
        self.fig, self.ax = plt.subplots()
        # 第二组含明显离群值，便于区分「须线包络」与「数据极值」
        self.data = [[1, 2, 3, 4, 5], [10, 11, 12, 13, 14, 100]]

    def teardown_method(self):
        plt.close(self.fig)

    def _assert_ratio(self, lower, upper):
        ylim = self.ax.get_ylim()
        assert (upper - lower) / (ylim[1] - ylim[0]) == pytest.approx(
            GOLDEN_RATIO, abs=1e-6
        )

    def test_default_envelope_is_data_extremes(self):
        """默认散点+离群值都绘制，包络等于数据极值"""
        plot_one_group_box_figure(self.data, ax=self.ax)
        flat = np.concatenate([np.asarray(d) for d in self.data])
        self._assert_ratio(flat.min(), flat.max())

    def test_hidden_fliers_and_dots_use_whiskers(self):
        """散点与离群值都不绘制时，包络只由须线端点决定"""
        plot_one_group_box_figure(
            self.data, ax=self.ax, show_dots=False, show_fliers=False
        )
        whiskers = [_box_whiskers(d) for d in self.data]
        lower = min(w[0] for w in whiskers)
        upper = max(w[1] for w in whiskers)
        assert np.max(self.data[1]) > upper  # 离群值确实被排除在包络外
        self._assert_ratio(lower, upper)
        assert self.ax.get_ylim()[1] < np.max(self.data[1])

    def test_fliers_only_envelope_includes_fliers(self):
        """只画离群值（不画散点）时，包络须包含离群值"""
        plot_one_group_box_figure(
            self.data, ax=self.ax, show_dots=False, show_fliers=True
        )
        flat = np.concatenate([np.asarray(d) for d in self.data])
        self._assert_ratio(flat.min(), flat.max())

    def test_dots_only_envelope_includes_outliers(self):
        """show_fliers=False 时散点包含全部数据点，包络仍为数据极值"""
        plot_one_group_box_figure(
            self.data, ax=self.ax, show_dots=True, show_fliers=False
        )
        flat = np.concatenate([np.asarray(d) for d in self.data])
        self._assert_ratio(flat.min(), flat.max())

    def test_mean_marker_outside_whiskers(self):
        """均值标记超出须线时，包络须包含均值"""
        data = [[0, 1, 2, 3, 100]]
        low_w, up_w, _ = _box_whiskers(data[0])
        mean_val = np.mean(data[0])
        assert mean_val > up_w
        plot_one_group_box_figure(
            data,
            ax=self.ax,
            show_dots=False,
            show_fliers=False,
            show_mean=True,
        )
        self._assert_ratio(low_w, mean_val)

    def test_statistic_annotation_inside_axes(self):
        """离群值被裁出轴外时，显著性标注仍须落在轴范围内"""
        plot_one_group_box_figure(
            self.data,
            ax=self.ax,
            show_dots=False,
            show_fliers=False,
            statistic=True,
            test_method=["external"],
            p_list=[0.01],
        )
        ylim = self.ax.get_ylim()
        assert self.ax.texts, "应至少存在一个显著性星号"
        for text in self.ax.texts:
            assert ylim[0] <= text.get_position()[1] <= ylim[1]


class TestPlotSingleViolinFigureGoldenRatioEnvelope:
    """小提琴图的 y 轴黄金比例应量小提琴本体（含 buffer）的包络"""

    def setup_method(self):
        self.fig, self.ax = plt.subplots()
        rng = np.random.default_rng(0)
        self.data = [rng.normal(1, 1, 30), rng.normal(3, 1, 30)]

    def teardown_method(self):
        plt.close(self.fig)

    def _assert_ratio(self):
        lower, upper = _violin_envelope(self.data)
        ylim = self.ax.get_ylim()
        assert (upper - lower) / (ylim[1] - ylim[0]) == pytest.approx(
            GOLDEN_RATIO, abs=1e-6
        )

    def test_default_envelope_is_violin_body(self):
        plot_one_group_violin_figure(self.data, ax=self.ax)
        self._assert_ratio()

    def test_without_dots_same_envelope(self):
        """散点位于小提琴本体范围内，开关散点不应改变 y 轴范围"""
        plot_one_group_violin_figure(self.data, ax=self.ax, show_dots=True)
        ylim_with_dots = self.ax.get_ylim()
        plot_one_group_violin_figure(self.data, ax=self.ax, show_dots=False)
        ylim_without_dots = self.ax.get_ylim()
        assert ylim_with_dots == ylim_without_dots
        self._assert_ratio()

    def test_statistic_annotation_inside_axes(self):
        plot_one_group_violin_figure(
            self.data,
            ax=self.ax,
            show_dots=False,
            statistic=True,
            test_method=["external"],
            p_list=[0.01],
        )
        ylim = self.ax.get_ylim()
        assert self.ax.texts, "应至少存在一个显著性星号"
        for text in self.ax.texts:
            assert ylim[0] <= text.get_position()[1] <= ylim[1]

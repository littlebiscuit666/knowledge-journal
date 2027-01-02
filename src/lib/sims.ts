/**
 * 数值模拟注册表。
 * 新增模拟器的步骤：在 src/pages/sims/<slug>.astro 建页面，然后在这里加一行即可——
 * 索引页卡片和侧栏数量角标都会自动更新。
 */
export interface Sim {
  /** 页面路径 /sims/<slug>/ */
  slug: string;
  title: string;
  description: string;
  /** ISO 日期，用于倒序排列 */
  date: string;
  tags: string[];
  /** 来源说明（论文/课程等），展示在卡片底部 */
  source?: string;
  /**
   * 卡片顶部预览条的 CSS background 简写。
   * 用纯 CSS 意在还原效果神韵（索引页保持零 JS），与真实效果以页面为准。
   */
  preview: string;
}

const ALL_SIMS: Sim[] = [
  {
    slug: 'mutualistic-basin-explorer',
    title: '吸引域交互实验室',
    description:
      '互惠-剥削快慢模型的吸引域探索器：后台 RK4 网格扫描实时渲染存活/灭绝吸引域底色、快慢零倾线与稳定极限环，点击或拖拽相平面换初值，「保留轨线」叠加对比。三个一键测试（u₀=0.06/0.35/0.82）直观演示非单调吸引域——太低灭绝、中间振荡、太高过冲灭绝；五个 r_u 预设穿越 Regime I→II→III，直达同宿危机后「脉冲投放也无法救回」的全灭绝区。',
    date: '2027-01-02',
    tags: ['吸引域', '极限环', '快慢系统', '互惠网络'],
    source: '生态位韧性论文 · 第二篇模型',
    preview:
      'radial-gradient(ellipse at 42% 52%, transparent 50%, rgba(214,40,40,0.9) 53%, rgba(214,40,40,0.9) 56%, transparent 60%) 0 0 / 100% 100% no-repeat, radial-gradient(circle at 42% 52%, rgba(253,224,71,0.95) 0 5px, transparent 6px) 0 0 / 100% 100% no-repeat, linear-gradient(100deg, #bce3de 0%, #bce3de 55%, #f5d8d2 62%, #f5d8d2 100%)',
  },
  {
    slug: 'fast-slow-limit-cycle',
    title: '快慢系统与极限环',
    description:
      '植物–传粉者互惠模型的交互式相平面模拟器：RK4 数值积分实时演算轨线，雅可比矩阵诊断平衡点性质，三个滑杆（ε 快慢分离、η 剥削代价、r_u 内禀增长率）+ 四个预设演示极限环何时出现、何时消失。点击相平面任意位置可换初值。',
    date: '2026-12-05',
    tags: ['动力系统', 'Hopf分岔', '松弛振荡'],
    source: '生态位韧性论文 · 第4节',
    preview:
      'radial-gradient(ellipse at center, transparent 58%, rgba(220,38,38,0.85) 60%, rgba(220,38,38,0.85) 63%, transparent 66%) 50% 52% / 82% 92% no-repeat, radial-gradient(circle at 50% 50%, rgba(253,224,71,0.95) 0 6px, transparent 7px) 68% 28% / 100% 100% no-repeat, radial-gradient(circle at 50% 50%, rgba(124,58,237,0.9) 0 5px, transparent 6px) 58% 70% / 100% 100% no-repeat, linear-gradient(115deg, #0b1220 0%, #1e3a5f 100%)',
  },
  {
    slug: 'predation-allee-uniform-s',
    title: '50物种捕食网络·统一自限模型',
    description:
      '最终研究模型的交互式模拟器：50 物种生态位捕食网络 + 迁入 B + 强 Allee 效应 + 统一自限 s=0.06。拖动主参数 p 实时 RK4 重积分（Web Worker 本地计算），四个预设演示同一条平衡分支上的两个临界转变——超临界 Hopf p≈0.270958（振荡→稳定）与鞍结 p≈0.934397（物种 23 丰度折叠）。支持 p 自动扫描、50 色 Turbo 曲线、逐物种放大。',
    date: '2026-12-31',
    tags: ['捕食网络', 'Hopf分岔', '鞍结分岔', 'Allee效应'],
    source: '捕食网络论文 · 最终研究模型',
    preview:
      'repeating-linear-gradient(92deg, transparent 0 18px, rgba(217,119,6,0.75) 18px 21px, transparent 21px 39px) 0 58% / 100% 42% no-repeat, repeating-linear-gradient(92deg, transparent 0 26px, rgba(5,150,105,0.55) 26px 28px, transparent 28px 52px) 0 66% / 100% 30% no-repeat, radial-gradient(circle at 76% 30%, rgba(37,99,235,0.85) 0 6px, transparent 7px) 0 0 / 100% 100% no-repeat, linear-gradient(120deg, #0b1220 0%, #173a2b 100%)',
  },
  {
    slug: 'predation-shared-flux',
    title: '50物种捕食网络·共享捕食通量',
    description:
      '机制更完整的原始模型模拟器：被捕食压力按猎物饱和 1+h·x_j、捕食增益按捕食者饱和 1+h·x_i，同一份捕食通量被两类群共享。数值延拓发现 4 个分岔点分布在两条平衡分支上（Hopf 0.270712/0.495240，鞍结 0.468103/0.592037）；预设标注第二条分支，第一条分支可手动输入 p 验证。',
    date: '2026-12-31',
    tags: ['捕食网络', '双分支', 'Hopf分岔', '鞍结分岔'],
    source: '捕食网络论文 · 原始机制模型',
    preview:
      'repeating-linear-gradient(88deg, transparent 0 15px, rgba(37,99,235,0.7) 15px 17px, transparent 17px 33px) 0 55% / 100% 40% no-repeat, repeating-linear-gradient(88deg, transparent 0 22px, rgba(217,119,6,0.5) 22px 24px, transparent 24px 46px) 0 67% / 100% 26% no-repeat, radial-gradient(circle at 62% 26%, rgba(5,150,105,0.8) 0 5px, transparent 6px) 0 0 / 100% 100% no-repeat, linear-gradient(115deg, #0b1220 0%, #1e3a5f 100%)',
  },
  {
    slug: 'competition-classic',
    title: '经典生态位竞争模型·谱理论对照',
    description:
      '实对称 Toeplitz 竞争模型（N=50, r_i=1, s=0.06, α=0.75, σ=6）的交互式模拟器：谱理论正定性临界点 p_c = 1 + s/λ_min(W) = 0.920（无需求解平衡点）与实际首次物种灭绝 0.943121（物种 8 和 43，相对误差 2.45%）的定量对照，直观呈现「平衡点可行性先于稳定性条件失效」。',
    date: '2026-12-31',
    tags: ['竞争网络', 'Toeplitz谱理论', '多稳态', '鞍结分岔'],
    source: '竞争模型论文 · 谱理论线',
    preview:
      'linear-gradient(180deg, transparent 0 38%, rgba(37,99,235,0.0) 38% 40%, rgba(37,99,235,0.75) 40% 42%, rgba(37,99,235,0.0) 42% 58%, rgba(220,38,38,0.7) 58% 60%, transparent 60%) 0 0 / 100% 100% no-repeat, radial-gradient(circle at 24% 56%, rgba(5,150,105,0.9) 0 5px, transparent 6px) 0 0 / 100% 100% no-repeat, radial-gradient(circle at 76% 56%, rgba(5,150,105,0.9) 0 5px, transparent 6px) 0 0 / 100% 100% no-repeat, linear-gradient(115deg, #0b1220 0%, #14313f 100%)',
  },
  {
    slug: 'competition-ab',
    title: '非线性竞争模型·双初值多稳态',
    description:
      '加入 Allee 效应与饱和响应的竞争模型双初值模拟器：固定 p=0.8，两组随机初值收敛到不同稳定平衡状态（多稳态直观演示）；沿两条稳定分支数值延拓得到两个鞍结分岔 0.806981 / 0.811084（均通过零特征值与非退化检验）。理论侧已证明 0 ≤ p ≤ 0.1 至少两个稳定平衡点（Toeplitz 谱性质 + 不变区域 + 势函数凸性）。',
    date: '2026-12-31',
    tags: ['竞争网络', 'Allee效应', '多稳态', '鞍结分岔'],
    source: '竞争模型论文 · 非线性线',
    preview:
      'linear-gradient(180deg, transparent 0 30%, rgba(37,99,235,0.75) 30% 32%, transparent 32% 70%, rgba(217,119,6,0.75) 70% 72%, transparent 72%) 0 0 / 100% 100% no-repeat, radial-gradient(circle at 70% 34%, rgba(220,38,38,0.9) 0 6px, transparent 7px) 0 0 / 100% 100% no-repeat, radial-gradient(circle at 82% 66%, rgba(220,38,38,0.9) 0 6px, transparent 7px) 0 0 / 100% 100% no-repeat, linear-gradient(115deg, #0b1220 0%, #1e3a5f 100%)',
  },
];

export const SIMS: Sim[] = ALL_SIMS.sort((a, b) => b.date.localeCompare(a.date));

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
];

export const SIMS: Sim[] = ALL_SIMS.sort((a, b) => b.date.localeCompare(a.date));

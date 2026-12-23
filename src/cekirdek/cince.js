// 中文版全部文字与排版差异。覆盖在土耳其语之上；这里没有的字段沿用土耳其语。
// 汉字是单线骨架字（zh-harfler.json），字宽 1 em，排版和尺寸按中文重新调过。
// 中文的手抖幅度单独缩放：见 src/yazi/yazi.js 的 ZH_TITREME。

/** 绕口令：开头是黑板上的那行，全文铺满教室；按逗号分成两半循环（“，”）。 */
export const TEKERLEME_ZH = '很久很久以前，群山之中有座古庙，庙里住着一位老和尚，老和尚正给小和尚讲故事，讲的是：从前有座山，山里有座庙，庙里有个老和尚，正在给小和尚讲故事，走了一小段，又走了很长一段，翻过一座座山，越过一条条河，走了不知多少路，回头望一望，原来只走出一粒米的距离。';
export const TEKERLEME_YARI_ZH = 7;

/** 黑板上的第一行是绕口令的前缀，余下的由 odayazi 接上。 */
const EVVEL_ZH = TEKERLEME_ZH.slice(0, 68);

/** yazilar.js: 编号 -> 改变的字段 */
export const YAZI_ZH = {
  soru: { metin: '人工智能是什么？', y: 1.79, boy: 0.30, sure: 6.0, kalin: 0.019 },
  varmis: { metin: '很久很久', y: 1.33, boy: 0.27, sure: 3.1, kalin: 0.017 },
  yokmus: { metin: '以前。', x: 0.40, y: 1.33, boy: 0.27, sure: 1.4, kalin: 0.017 },
  tahmin: { metin: '它猜中了下一个字。', y: 1.01, boy: 0.165, sure: 2.9, kalin: 0.011 },
  evvel: { metin: EVVEL_ZH, sure: 4.4, hizlan: 2.2, kalin: 0.0050 },
  okudun: { metin: '看懂了吗？', y: 1.52, boy: 0.28, sure: 2.1, kalin: 0.023 },
  arpa: { metin: '不过一粒米。', y: 1.545, boy: 0.045, sure: 1.2, kalin: 0.0048 },
  arpa2: { metin: '二〇一九年：三秒的工作', y: 1.432, boy: 0.0175, sure: 0.95, kalin: 0.0028 },
  arpa3: { metin: '一厘米：人类的三秒', y: 1.385, boy: 0.0145, sure: 0.75, kalin: 0.0024 },
  az: { metin: '走了一小段，', x: -1.24, y: 1.56, boy: 0.115, sure: 0.95, kalin: 0.0092 },
  az2: { metin: '二〇二三年：四分钟的工作', y: 1.355, boy: 0.062, sure: 0.95, kalin: 0.0060 },
  uz: { metin: '走了很长一段，', x: -1.50, y: 1.565, boy: 0.135, sure: 0.95, kalin: 0.0120 },
  uz2: { metin: '二〇二五年：一小时的工作', y: 1.36, boy: 0.064, sure: 1.2, kalin: 0.0070 },
  dere: { metin: '翻过山，越过海。', y: 0.30, boy: 0.095, sure: 1.15, kalin: 0.0140 },
  dere2: { metin: '二〇二六年：约四十小时的工作', y: 0.138, boy: 0.060, sure: 0.95, kalin: 0.0090 },
  dere3: { metin: '到窗边用了六年，到海边用了十八个月。', y: 0.021, boy: 0.038, sure: 0.95, kalin: 0.0070 },
  karsi: { metin: '对岸：只是猜测。', y: 0.33, boy: 0.085, sure: 1.2, kalin: 0.0130 },
  karsi2: { metin: '若趋势延续，二〇二七年夏：一个月的工作', y: 0.195, boy: 0.045, sure: 1.3, kalin: 0.0080 },
  kendi: { metin: '如果粉笔\n画出更好的粉笔呢？', y: 0.33, boy: 0.085, satirAra: 2.4, sure: 2.7, kalin: 0.0115 },
  tekillik: { metin: '奇点。', x: 0.0, y: -0.015, boy: 0.17, sure: 1.9, kalin: 0.0120 },
  silgi: { metin: '板擦\n还在\n你手里。', x: 0.34, y: 1.659, boy: 0.10, satirAra: 2.0, sure: 3.6, kalin: 0.0105 },
};
/** 星空里的调查：选项用调查本身的措辞 */
export const MASAL_ZH = { baslik: '童话，还是现实？', kume: [{ n: 53, soz: '很有可能' }, { n: 44, soz: '一半一半' }, { n: 92, soz: '可能性不大' }], alt: '一八九位研究者，二〇二四年调查' };
/** 星空里的两行字、回头时的一行字 */
export const OTESI_ZH = ['再往前', '就看不见了。'];
export const DONUP_ZH = '回头一看。';
/** 路上的日期 */
export const TARIH_ZH = { 'Şubat 2019': '二〇一九年二月', 'Mart 2023': '二〇二三年三月', 'Şubat 2025': '二〇二五年二月', 'Ağustos 2025': '二〇二五年八月', 'Kasım 2025': '二〇二五年十一月', 'Şubat 2026': '二〇二六年二月', 'Nisan 2026': '二〇二六年四月', 'Haziran 2026': '二〇二六年六月', 'Temmuz 2026': '二〇二六年七月', 'Eylül 2026': '二〇二六年九月' };
/** 街上的店铺招牌（顺序与原文 ESNAF 一一对应） */
export const ESNAF_ZH = ['裁缝', '理发', '五金', '肉铺', '文具', '面包', '杂货', '茶馆', '美发', '旧书', '炒货', '饼店', '钟表', '轮胎', '木工', '修补', '小卖', '布艺', '腌菜', '电器', '果蔬', '唱片', '鞋匠'];
/** 路面的字：学校门口、减速 */
export const YOL_ZH = ['学校', '慢行'];
export const BAKKAL_ZH = '杂货店';
/** 黑板上擦旧的旧课 */
export const DERS_ZH = { 'Ödev: sayfa 42': '作业：第四十二页', 'Çevre = 2 . 3 . 5 = 30': '周长：二乘三乘五等于三十', 'Alan = a . h : 2': '面积等于底乘高除以二', '12 . 5 : 2 = 30': '十二乘五除以二等于三十', 'Konu: üçgenler': '今天：三角形', 'Soru 3': '第三题', 'yağmur, bulut, deniz': '雨、云、海' };

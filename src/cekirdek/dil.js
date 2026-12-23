// Filmin dili: 'tr' (varsayılan), 'en' ya da 'zhcn'. TEB_DIL ortam değişkeninden gelir; tarayıcı paketinde derleme anında sabitlenir (kontrol/tarayici.mjs).
// Türkçe yol olduğu gibi durur. İngilizcenin metinleri ingilizce.js, Çincenin metinleri cince.js içindedir.
export const DIL = process.env.TEB_DIL === 'en' ? 'en' : process.env.TEB_DIL === 'zhcn' ? 'zhcn' : 'tr';
/** Dile göre seçer: dilde(türkçesi, ingilizcesi, çincesi) */
export const dilde = (tr, en, zh = tr) => DIL === 'en' ? en : DIL === 'zhcn' ? zh : tr;

import type { Lang, Meta, Niveau, Qualite, Sys, Ui } from "./types";

const ORD = ["الأولى", "الثانية", "الثالثة", "الرابعة", "الخامسة", "السادسة", "السابعة", "الثامنة", "التاسعة"];

export interface Classe { fr: string; ar: string; age: number; st: "prim" | "col" | "lyc"; sec?: boolean }

export const CLASSES: Record<Sys, Classe[]> = {
  fr: [
    ...["CP", "CE1", "CE2", "CM1", "CM2"].map((c, i) => ({ fr: c, ar: c, age: 6 + i, st: "prim" as const })),
    ...["6e", "5e", "4e", "3e"].map((c, i) => ({ fr: c, ar: c, age: 11 + i, st: "col" as const })),
    ...["2nde", "1re", "Terminale"].map((c, i) => ({ fr: c, ar: c, age: 15 + i, st: "lyc" as const })),
  ],
  tn: [
    ...[1, 2, 3, 4, 5, 6, 7, 8, 9].map((i) => ({
      fr: `${i}${i === 1 ? "re" : "e"} année de base` + (i > 6 ? " (collège)" : ""),
      ar: `السنة ${ORD[i - 1]} أساسي` + (i > 6 ? " (إعدادي)" : ""),
      age: 5 + i,
      st: (i > 6 ? "col" : "prim") as "col" | "prim",
    })),
    ...[1, 2, 3, 4].map((i) => ({
      fr: `${i}${i === 1 ? "re" : "e"} année secondaire` + (i === 4 ? " (baccalauréat)" : ""),
      ar: `السنة ${ORD[i - 1]} ثانوي` + (i === 4 ? " (باكالوريا)" : ""),
      age: 14 + i,
      st: "lyc" as const,
      sec: i > 1,
    })),
  ],
};
export const DEF_CLS: Record<Sys, number> = { fr: 3, tn: 4 };

export const SECTIONS: [string, string][] = [
  ["Lettres", "آداب"], ["Sciences", "علوم"], ["Mathématiques", "رياضيات"],
  ["Sciences expérimentales", "علوم تجريبية"], ["Sciences techniques", "العلوم التقنية"],
  ["Sciences de l’informatique", "علوم الإعلامية"], ["Économie et gestion", "اقتصاد وتصرّف"],
  ["Économie et services", "اقتصاد وخدمات"], ["Sport", "رياضة"],
];

// [nom français, nom arabe, groupe de langue]
export const SUBJ: Record<Sys, [string, string, "fr" | "ar" | "en" | "sci"][]> = {
  fr: [
    ["Français", "الفرنسية", "fr"], ["Mathématiques", "الرياضيات", "fr"], ["Sciences", "العلوم", "fr"],
    ["Histoire", "التاريخ", "fr"], ["Géographie", "الجغرافيا", "fr"], ["Anglais", "الإنجليزية", "fr"],
    ["Enseignement moral et civique", "التربية الأخلاقية والمدنية", "fr"], ["Physique-chimie", "الفيزياء والكيمياء", "fr"],
    ["SVT", "علوم الحياة والأرض", "fr"], ["Philosophie", "الفلسفة", "fr"], ["Autre", "أخرى", "fr"],
  ],
  tn: [
    ["Arabe", "العربية", "ar"], ["Français", "الفرنسية", "fr"], ["Anglais", "الإنجليزية", "en"],
    ["Mathématiques", "الرياضيات", "sci"], ["Éveil scientifique", "الإيقاظ العلمي", "sci"],
    ["Sciences de la vie et de la Terre", "علوم الحياة والأرض", "sci"], ["Sciences physiques", "العلوم الفيزيائية", "sci"],
    ["Technologie", "التربية التكنولوجية", "sci"], ["Informatique", "الإعلامية", "sci"],
    ["Histoire-géographie", "التاريخ والجغرافيا", "ar"], ["Éducation islamique", "التربية الإسلامية", "ar"],
    ["Éducation civique", "التربية المدنية", "ar"], ["Philosophie", "الفلسفة", "ar"],
    ["Économie et gestion", "الاقتصاد والتصرّف", "sci"], ["Autre", "أخرى", "ar"],
  ],
};

export interface Choice { sys: Sys; cls: number; sec: number; mat: number; lng: "auto" | Lang; niveau: Niveau; qualite: Qualite }

export function buildMeta(c: Choice): Meta {
  const cl = CLASSES[c.sys][c.cls] ?? CLASSES[c.sys][0];
  const s = SUBJ[c.sys][c.mat] ?? SUBJ[c.sys][0];
  let lang: Lang;
  if (c.lng === "auto") lang = s[2] === "sci" ? (c.sys === "tn" && cl.st !== "lyc" ? "ar" : "fr") : s[2];
  else lang = c.lng;
  return {
    sys: c.sys, cls: cl.fr, clsAr: cl.ar, age: cl.age, st: cl.st,
    sec: cl.sec ? (SECTIONS[c.sec] ?? SECTIONS[0])[0] : "",
    subj: s[0], subjAr: s[1], lang, niveau: c.niveau,
    qualite: c.qualite === "standard" || c.qualite === "superieure" ? c.qualite : "auto",
  };
}

export const UI: Record<Ui, Record<string, string>> = {
  fr: {
    title: "Atelier d'évaluations", sub: "Dépose les photos d'une leçon : Claude prépare l'évaluation sur 20 et son corrigé, prêts à imprimer.",
    newEval: "Nouvelle évaluation", dropB: "Ajoute les photos de la leçon", dropS: "Clique ici ou glisse les photos (cahier, manuel, fiches)",
    sys: "Pays", tn: "Tunisie", fr: "France", cls: "Classe", sec: "Section", mat: "Matière", lng: "Langue de l'évaluation",
    auto: "Automatique (selon la matière)", ar: "Arabe", frL: "Français", en: "Anglais", niv: "Difficulté",
    habituel: "Habituelle", facile: "Plus facile", difficile: "Plus difficile", tit: "Titre de la leçon (facultatif)",
    titPh: "Exemple : L'imparfait, pages 34 à 43…", cons: "Consignes particulières (facultatif)",
    consPh: "Exemple : fais un focus sur l'exercice 23 page 43, ajoute le verbe partir…", go: "Préparer l'évaluation",
    hist: "Mes évaluations", empty: "Aucune évaluation pour l'instant. La première apparaîtra ici.",
    privacy: "Les photos ne sont pas conservées, seulement les évaluations.",
    tS: "Sujet", tC: "Corrigé", pS: "Imprimer / PDF du sujet", pC: "Imprimer / PDF du corrigé",
    vE: "Variante plus facile", vA: "Autre version", vD: "Variante plus difficile", del: "Supprimer", delC: "Confirmer la suppression",
    modPh: "Demander une modification : « remplace l'exercice 3 », « garde un barème sur 20 »…", modGo: "Modifier",
    open: "Ouvrir", remove: "Retirer la photo", needPhoto: "Ajoute au moins une photo de la leçon (ou décris-la dans les consignes).",
    reading: "Claude lit les photos et réfléchit…", writing: "Claude rédige l'évaluation… ({n} caractères)", ready: "Évaluation prête.",
    newV: "Claude prépare la nouvelle version…", newReady: "Nouvelle version prête.", err: "Une erreur est survenue. Réessaie.",
    total: "Attention : le total fait {n} points. Tu peux demander « mets le barème sur 20 ».", tooMany: "8 photos au maximum.",
    tooBig: "Les photos sont trop lourdes : retire-en une ou deux.", logout: "Se déconnecter", notAllowed:
      "Ton compte est créé, mais il n'a pas encore accès à la création d'évaluations. Demande à l'administrateur de t'ajouter.",
    login: "Connexion", email: "Ton adresse e-mail", send: "Recevoir mon code de connexion",
    sent: "C'est envoyé ! Ouvre l'e-mail et clique sur le lien, ou recopie le code à 6 chiffres ci-dessous.",
    code: "Code reçu par e-mail", verify: "Se connecter", badCode: "Code incorrect ou expiré.", other: "Utiliser une autre adresse",
    loginIntro: "Entre ton adresse e-mail : tu recevras un lien et un code pour te connecter, sans mot de passe.",
    sendErr: "L'e-mail n'a pas pu être envoyé. Réessaie dans une minute.", print: "Imprimer / enregistrer en PDF",
    qual: "Qualité", qAuto: "Automatique (selon la classe)", qStd: "Standard (Sonnet, plus économique)", qSup: "Supérieure (Opus)",
    qHelp: "Automatique : Sonnet au primaire, Opus à partir du collège. Les petites modifications utilisent Sonnet.",
    printHint: "Dans la fenêtre d'impression, choisis « Enregistrer au format PDF » pour obtenir le fichier.", back: "Retour à l'atelier",
  },
  ar: {
    title: "ورشة إعداد الفروض", sub: "أضف صور الدرس: يُعِدّ Claude فرضًا على 20 مع إصلاحه، جاهزين للطباعة.",
    newEval: "فرض جديد", dropB: "أضف صور الدرس", dropS: "انقر هنا أو اسحب الصور (الكرّاس، الكتاب المدرسي، البطاقات)",
    sys: "البلد", tn: "تونس", fr: "فرنسا", cls: "المستوى", sec: "الشعبة", mat: "المادة", lng: "لغة الفرض",
    auto: "تلقائي (حسب المادة)", ar: "العربية", frL: "الفرنسية", en: "الإنجليزية", niv: "درجة الصعوبة",
    habituel: "عادية", facile: "أسهل", difficile: "أصعب", tit: "عنوان الدرس (اختياري)",
    titPh: "مثال: الجملة الفعلية، الصفحات 34 إلى 43…", cons: "تعليمات خاصة (اختياري)",
    consPh: "مثال: ركّز على التمرين 23 صفحة 43، أضف مسألة…", go: "إعداد الفرض",
    hist: "فروضي", empty: "لا توجد فروض بعد. سيظهر أوّل فرض هنا.", privacy: "لا تُحفظ الصور، تُحفظ الفروض فقط.",
    tS: "نصّ الفرض", tC: "الإصلاح", pS: "طباعة / PDF نصّ الفرض", pC: "طباعة / PDF الإصلاح",
    vE: "نسخة أسهل", vA: "نسخة أخرى", vD: "نسخة أصعب", del: "حذف", delC: "تأكيد الحذف",
    modPh: "اطلب تعديلًا: «عوّض التمرين 3»، «اجعل التنقيط على 20»…", modGo: "تعديل",
    open: "فتح", remove: "حذف الصورة", needPhoto: "أضف صورة واحدة على الأقلّ من الدرس (أو صِفه في التعليمات).",
    reading: "Claude يقرأ الصور ويفكّر…", writing: "Claude يكتب الفرض… ({n} حرفًا)", ready: "الفرض جاهز.",
    newV: "Claude يُعِدّ النسخة الجديدة…", newReady: "النسخة الجديدة جاهزة.", err: "حدث خطأ. أعد المحاولة.",
    total: "تنبيه: مجموع النقاط {n}. يمكنك أن تطلب «اجعل التنقيط على 20».", tooMany: "8 صور على الأكثر.",
    tooBig: "الصور ثقيلة جدًّا: احذف صورة أو صورتين.", logout: "تسجيل الخروج",
    notAllowed: "تمّ إنشاء حسابك، لكن لم يُفتح له بعدُ إعداد الفروض. اطلب من المشرف إضافتك.",
    login: "تسجيل الدخول", email: "بريدك الإلكتروني", send: "استلام رمز الدخول",
    sent: "تمّ الإرسال! افتح الرسالة وانقر على الرابط، أو انسخ الرمز المكوّن من 6 أرقام أدناه.",
    code: "الرمز المستلم بالبريد", verify: "دخول", badCode: "الرمز غير صحيح أو منتهي الصلاحية.", other: "استعمال بريد آخر",
    loginIntro: "أدخل بريدك الإلكتروني: ستصلك رسالة فيها رابط ورمز للدخول، دون كلمة سرّ.",
    sendErr: "تعذّر إرسال الرسالة. أعد المحاولة بعد دقيقة.", print: "طباعة / حفظ بصيغة PDF",
    qual: "الجودة", qAuto: "تلقائي (حسب المستوى)", qStd: "عادية (Sonnet، أقلّ كلفة)", qSup: "عالية (Opus)",
    qHelp: "تلقائي: نموذج \u2068Sonnet\u2069 في الابتدائي، ونموذج \u2068Opus\u2069 بداية من الإعدادي. التعديلات الصغيرة تستعمل نموذج \u2068Sonnet\u2069.",
    printHint: "في نافذة الطباعة، اختر «حفظ بصيغة PDF» للحصول على الملف.", back: "العودة إلى الورشة",
  },
};

export function t(ui: Ui, k: string, n?: string | number) {
  return (UI[ui][k] ?? UI.fr[k] ?? k).replace("{n}", n == null ? "" : String(n));
}

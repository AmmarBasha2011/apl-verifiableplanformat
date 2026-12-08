# مكتبة verifiableplanformat للغة APL

مكتبة vpf للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vpf`.

## التثبيت

```
عمار مكتبة تحميل verifiableplanformat
```

أو من داخل مشروعك:

```apl
استورد vpf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `vpf`، فلازم تكون متسطبة:

```
pip install verifiableplanformat
```

## الكلمات اللي بتضيفها

**10 عنصراً عربياً** (الدوال: 8، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فبف_أنواع_بدء` | `vpf.types.Start` | دالة |
| `فبف_أنواع_بروف` | `vpf.types.Proof` | دالة |
| `فبف_أنواع_بروفس_من` | `vpf.types.proofs_of` | دالة |
| `فبف_أنواع_بلان` | `vpf.types.Plan` | دالة |
| `فبف_أنواع_ستيب` | `vpf.types.Step` | دالة |
| `فبف_أنواع_ليميتس` | `vpf.types.Limits` | دالة |
| `فبف_أنواع_نيد` | `vpf.types.Need` | دالة |
| `فبف_كلي_مين` | `vpf.cli.main` | دالة |
| `فبف_أنواع_ستشيما` | `vpf.types.SCHEMA` | ثابت |
| `فبف_ستشيما` | `vpf.SCHEMA` | ثابت |

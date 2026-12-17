# مسار | Masar Vector

أداة محلية لتحويل الصور النقطية إلى مسارات قابلة للتعديل. افتح `index.html` مباشرة بعد فك الضغط؛ لا خادم، لا رفع للصور، ولا مفتاح API.

**المدخلات:** PNG وJPEG وWebP وBMP وأول إطار من GIF، بحسب دعم المتصفح.
**المخرجات:** SVG وPDF وEPS. لا تُضمّن الصورة الأصلية داخل الملفات الثلاثة.

- **مطابقة البكسلات:** أشكال صغيرة على حدود البكسل، مع جمع البكسلات المتجاورة المتطابقة. هذا الوضع ليس تنعيمًا للصورة ويُنتج ملفات أكبر. حدّه مليون بكسل؛ لا يُخفَّض الحجم بصمت.
- **التتبّع الناعم:** خطوط ومنحنيات عبر ImageTracerJS، بعدد ألوان قابل للاختيار. مناسب أكثر للشعارات والرسومات، لكنه تقريبي وقد يغير التفاصيل الدقيقة. حدّه 1.5 مليون بكسل.
- **قياس التطابق:** مقارنة مخرَج SVG بعد رسمه في المتصفح مع الصورة المفكوكة على المقاس الأصلي، بما فيها الشفافية المرئية. لا يُعرض 100% إلا إذا تطابقت البكسلات كلها. لا يُقصد بذلك التطابق في كل برنامج أو بعد التكبير أو مع إدارة ألوان مختلفة.
- **التصدير:** PDF يستخدم مسارات فيكتور ويدعم عتامة التعبئة؛ في EPS تُركّب الألوان شبه الشفافة على الأبيض. الملفات تتبع إحداثيات الصورة، لا إعدادات مصنع طباعة أو ألوان CMYK. لا يُصدر AI أو CDR أصليًا.

This is a dependency-vendored, offline-capable browser app for true path export. It uses deterministic geometry and image tracing rather than a generative AI model. ImageTracerJS 1.2.6 and its license are included in `index.html` and `LICENSE-ImageTracerJS.txt`.

## اختبارات
`CHROMIUM=/path/to/chromium python browser-test.py` (Playwright, Pillow, Poppler, Ghostscript). The test opens the actual app and exercises file upload, tracing, download, and rendering.

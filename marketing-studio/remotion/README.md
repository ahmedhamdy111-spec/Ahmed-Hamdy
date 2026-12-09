# Remotion (موشن جرافيك للريلز) — اتسطب 2026-12-09 بطلب أحمد

- الإصدار 4.0.549، ومعاه: transitions، وlottie، وmedia-utils، وshapes، وpaths، وnoise، وmotion-blur، وgoogle-fonts.
- السيرفر بيتنصف من جديد كل سيشن، فلازم `npm install` هنا الأول (node_modules مش في git).
- الرندر بمتصفح Playwright اللي على السيرفر:
  `npx remotion render src/index.jsx <Composition> out/x.mp4 --browser-executable=/opt/pw-browsers/chromium`
- `src/Test.jsx` تجربة صغيرة (الختم والرقم اللي بيعد وصورة بتنط). قبل الرندر حط صورة في `public/` وغيّر PHOTO لاسمها.
- **الرخصة:** Remotion مجاني للأفراد وللشركات اللي فيها 3 موظفين أو أقل. أحمد رد على سؤال «الشركة فيها كام موظف؟» بـ«١» (2026-12-09)، وفهمناها موظف واحد، فالاستخدام مجاني. لو العدد زاد عن 3، محتاجين Company License مدفوعة (remotion.pro).

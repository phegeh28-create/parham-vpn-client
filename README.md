# پرهام وی‌پی‌ان

کلاینت اندروید و دسکتاپ برای حساب فایرفاکس؛ ترافیک را از سرورهای موزیلا روی زیرساخت فستلی با تونل‌های امن اچ‌تی‌تی‌پی نسخهٔ یک، دو و سه رد می‌کند.

> این برنامه نسخهٔ تغییرنام‌یافتهٔ پرهام از [آرمان وی‌پی‌ان](https://github.com/armanlife/arman-vpn-client) است و بر پایهٔ همان کد ساخته شده. محصول رسمی موزیلا یا فایرفاکس نیست و وابسته به آن‌ها نیست. کد منبع با مجوز GPL-3.0 منتشر می‌شود؛ متن مجوز در فایل [LICENSE](LICENSE) است.

## امکانات

- رایگان با حساب فایرفاکس؛ طبق توضیح پروژهٔ اصلی، ماهی ۵۰ گیگابایت برای هر حساب
- انتخاب کشور با تست پینگ یا انتخاب خودکار بهترین سرور
- اتصال سریع، پایدار و امن
- مسیریابی هوشمند: انتخاب سایت‌ها و برنامه‌هایی که از وی‌پی‌ان رد نشوند
- دی‌ان‌اس رمزنگاری‌شده
- پشتیبانی از اندروید، ویندوز، مک و لینوکس
- رابط فارسی و چندزبانه، تم روشن و تیره
- بدون تبلیغ

## نصب اندروید

فایل نصبی را از بخش انتشارها (Releases) بگیرید:

- گوشی‌های امروزی: نسخهٔ `arm64-v8a` (کوچک‌تر)
- اگر مطمئن نیستید: نسخهٔ `universal` (روی همهٔ گوشی‌ها نصب می‌شود)

بعد از نصب، با حساب فایرفاکس خودتان وارد شوید و دکمهٔ اتصال را بزنید.

## ساخت از کد منبع

ساخت اندروید با فلاتر و هستهٔ گو انجام می‌شود؛ دستور کامل در گردش‌کار ساخت پروژه است: [`.github/workflows/build.yml`](.github/workflows/build.yml). اجرای دستی گردش‌کار (workflow_dispatch) فایل‌های نصبی اندروید را می‌سازد. برای انتشار نسخه، برچسب `v<version>` بزنید؛ نسخه باید با `app/pubspec.yaml` یکی باشد.

## مجوز و اعتبار

- پروژهٔ اصلی: [آرمان وی‌پی‌ان](https://github.com/armanlife/arman-vpn-client)
- مجوز: GPL-3.0 — هر نسخهٔ تغییرکرده هم باید با همین مجوز و به‌صورت باز منتشر شود.
- این برنامه ساختهٔ موزیلا نیست و موزیلا آن را تأیید یا پشتیبانی نمی‌کند. حساب، سقف مصرف و شرایط استفاده را موزیلا تعیین می‌کند.

---

# Parham VPN

A rebranded derivative of [Arman VPN](https://github.com/armanlife/arman-vpn-client) by Parham, under the GPL-3.0 license (see [LICENSE](LICENSE)). It works with a Firefox Account and carries traffic through Mozilla's servers on Fastly infrastructure over secure HTTP/1.1, HTTP/2 and HTTP/3 tunnels, for Android, Windows, macOS and Linux.

This is an unofficial, independent client. It is not made, owned, sponsored or endorsed by Mozilla, and is not affiliated with Mozilla in any way.

# Coolbird Vietnam Address for WooCommerce

<div align="right">
  <a href="README.md">🇺🇸 English</a>
</div>

[![WordPress Version](https://img.shields.io/badge/WordPress-5.0%2B-blue)](https://wordpress.org)
[![WooCommerce Version](https://img.shields.io/badge/WooCommerce-8.0%2B-purple)](https://woocommerce.com)
[![PHP Version](https://img.shields.io/badge/PHP-7.4%2B-777BB4)](https://www.php.net)
[![License](https://img.shields.io/badge/License-GPLv3-green.svg)](https://www.gnu.org/licenses/gpl-3.0)

Plugin Woo tối ưu cho thị trường Việt Nam với hệ thống chọn Tỉnh/Thành, Quận/Huyện, Xã/Phường.

<div align="center">
  <img src="screenshot1.png" alt="Checkout" width="600">
  <img src="screenshot2.png" alt="Settings" width="600">
</div>

---

## ✨ Tính năng

- ✅ Dropdown chọn **63 Tỉnh/Thành phố**
- ✅ Dropdown chọn **Quận/Huyện** theo tỉnh
- ✅ Dropdown chọn **Xã/Phường** theo quận
- ✅ Dữ liệu địa giới hành chính mới nhất (2024)
- ✅ Chuyển "First name & Last name" → "Họ và tên"
- ✅ Thêm trường số điện thoại người nhận
- ✅ Chuyển ₫ → VND, hỗ trợ PayPal
- ✅ Tính phí vận chuyển theo khu vực, cân nặng, đơn hàng
- ✅ Tương thích Woo Blocks Checkout & HPOS

---

## 🚀 Cài đặt

1. WordPress Admin → Plugins → Add New
2. Search "Coolbird Vietnam Address"
3. Install → Activate
4. Vào **Woo → Settings → Vietnam Address** để cấu hình

---

## 🛠️ Yêu cầu

| Phần mềm    | Phiên bản |
| ----------- | --------- |
| WordPress   | 5.0+      |
| WooCommerce | 8.0+      |
| PHP         | 7.4+      |

---

## Phát hành phiên bản mới

Thêm secret `SVN_PASSWORD` trong GitHub Actions của repo, dùng mật khẩu SVN WordPress.org của tài khoản `coolbird`. Chỉ cấp quyền đẩy tag phát hành cho người quản lý đáng tin cậy.

Cập nhật changelog, commit và đẩy mã nguồn lên `main`. Ví dụ, để phát hành 1.0.3 từ commit hiện tại, chạy `git tag v1.0.3` rồi `git push origin v1.0.3`.

GitHub Actions lấy phiên bản từ tag, build ZIP một lần, đính kèm vào GitHub Release và đưa nội dung ZIP lên trunk cùng tag mới trên SVN. Nếu bước đăng WordPress bị lỗi, hãy khắc phục rồi chạy lại job bị lỗi. Workflow giữ nguyên các tag SVN đã có. Chạy thủ công chỉ tạo bản phát hành trên GitHub.

## 📄 License

GPLv3 - Copyright (C) 2026 Nguyen Tan Hung

---

<div align="center">
  Made with ❤️ in Vietnam
</div>

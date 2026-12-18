# Coolbird Vietnam Address for WooCommerce

<div align="right">
  <a href="README.vi.md">🇻🇳 Tiếng Việt</a>
</div>

[![WordPress Version](https://img.shields.io/badge/WordPress-5.0%2B-blue)](https://wordpress.org)
[![WooCommerce Version](https://img.shields.io/badge/WooCommerce-8.0%2B-purple)](https://woocommerce.com)
[![PHP Version](https://img.shields.io/badge/PHP-7.4%2B-777BB4)](https://www.php.net)
[![License](https://img.shields.io/badge/License-GPLv3-green.svg)](https://www.gnu.org/licenses/gpl-3.0)

<div align="center" style="margin-top:12px;margin-bottom:12px;">
  <a href="https://vi.wordpress.org/plugins/coolbird-vietnam-address/" title="Coolbird Vietnam Address trên vi.wordpress.org">
    <img src="https://img.shields.io/badge/WordPress.org-Plugin-0073aa?logo=wordpress&logoColor=white&style=for-the-badge" alt="WordPress.org Plugin" style="width:260px;height:auto;">
  </a>
</div>

Woocommerce plugin optimized for the Vietnamese market with Province/City, District, and Ward/Commune selection system.

<div align="center">
  <div style="max-width:900px;margin:0 auto;text-align:center;">
    <img src="screenshot1.png" alt="Checkout" style="width:100%;height:auto;margin-bottom:16px;">
    <img src="screenshot2.png" alt="Settings" style="width:100%;height:auto;">
  </div>
</div>

---

## Features

- ✅ Dropdown to select **63 Provinces/Cities**
- ✅ Dropdown to select **Districts** based on province
- ✅ Dropdown to select **Wards/Communes** based on district
- ✅ Latest Vietnamese administrative data (2024)
- ✅ Combine "First name & Last name" → "Full name"
- ✅ Add recipient phone field
- ✅ Convert ₫ → VND, PayPal support
- ✅ Shipping rates by zone, weight, order total
- ✅ Woo Blocks Checkout & HPOS compatible

---

## Installation

1. WordPress Admin → Plugins → Add New
2. Search "Coolbird Vietnam Address"
3. Install → Activate
4. Go to **Woo → Settings → Vietnam Address** to configure

---

## Requirements

| Software    | Version |
| ----------- | ------- |
| WordPress   | 5.0+    |
| WooCommerce | 8.0+    |
| PHP         | 7.4+    |

---

## Publish a release

Set the repository Actions secret `SVN_PASSWORD` to the WordPress.org SVN password for `coolbird`. Only trusted maintainers should have permission to push release tags.

Update the changelog, commit the release on `main`, and push a new stable tag. For example, to publish 1.0.3 from the current commit, run `git tag v1.0.3` and `git push origin v1.0.3`.

GitHub Actions builds the ZIP once using the tag version, attaches it to the GitHub release and publishes its contents to SVN trunk and a new version tag. If WordPress publishing fails, fix the cause and rerun the failed job. Existing SVN tags are never overwritten. Manual runs publish to GitHub only.

## License

GPLv3 - Copyright (C) 2026 Nguyen Tan Hung

---

<div align="center">
  Made with ❤️ in Vietnam
</div>

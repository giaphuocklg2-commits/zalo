# 🤖 Hướng Dẫn Cài Đặt Zalo Bot - Chuyển Đổi Link Tiếp Thị

Hướng dẫn này sẽ giúp bạn thiết lập và chạy bot Zalo tự động chuyển đổi link Shopee thành link tiếp thị liên kết.

## 📋 Yêu Cầu

- Python 3.14 (hoặc 3.11/3.13)
- Tài khoản Zalo
- Tài khoản Shopee Affiliate (để lấy Affiliate ID)

## 🔑 Lấy API Keys

### 1. Tạo Bot Zalo và Lấy Bot Token

#### Bước 1: Truy cập Zalo OA

1. Mở ứng dụng **Zalo** trên điện thoại
2. Tìm kiếm OA **"Zalo Bot Manager"**
3. Chọn **"Tạo bot"** trong menu cửa sổ chat để truy cập ứng dụng Zalo Bot Creator

#### Bước 2: Thiết lập thông tin Bot

1. Nhập **tên Bot** (bắt buộc bắt đầu bằng tiền tố **Bot**, ví dụ: `Bot MyShop`) và các thông tin cần thiết
2. Nhấn **"Tạo Bot"** để xác nhận
3. Sau khi tạo thành công, hệ thống sẽ gửi:
   - Thông tin Bot
   - **Bot Token** qua tin nhắn cho tài khoản Zalo của bạn
4. Sao chép **Bot Token** này - bạn sẽ cần nó cho file `.env`

**Tài liệu tham khảo:** [https://bot.zapps.me/docs/create-bot/](https://bot.zapps.me/docs/create-bot/)

### 2. Lấy Shopee Affiliate ID

1. Đăng nhập vào [Shopee Affiliate](https://affiliate.shopee.vn/)
2. Vào phần **Hồ sơ** hoặc **Cài đặt tài khoản**
3. Tìm và sao chép **Affiliate ID** của bạn
4. Nhập Affiliate ID vào file `.env`

### 3. (Tùy chọn) Lấy Bit.ly API Key

1. Đăng nhập vào [Bitly](https://bitly.com/)
2. Vào phần **Settings** > **Advanced Settings** > **API Access**
3. Tạo token mới và sao chép
4. Nhập API Key vào file `.env`

## ⚙️ Cài Đặt & Thiết Lập

### Bước 1: Clone hoặc Tải Project

Di chuyển đến thư mục bot:
```bash
cd /đường/dẫn/đến/bot
```

### Bước 2: Tạo File Environment

Sao chép file environment mẫu:
```bash
cp .env.example .env
```

Chỉnh sửa file `.env` với các key thực tế của bạn:
```env
ZALO_BOT_TOKEN=zalo_bot_token_của_bạn
SHOPEE_AFFILIATE_ID=affiliate_id_của_bạn
BITLY_API_KEY=bitly_api_key_của_bạn (tùy chọn)
```

**Lưu ý:** Bot sẽ tự động lấy tên hiển thị từ Zalo API khi khởi động, không cần cấu hình `BOT_NAME` trong `.env`.

### Bước 3: Thiết Lập Môi Trường

Chạy script thiết lập lần đầu tiên:
```bash
./setup.sh
```

Script sẽ:
- Tạo virtual environment với Python 3.11
- Cài đặt tất cả dependencies
- Kiểm tra file .env

### Bước 4: Chạy Bot

Sau khi thiết lập, chạy bot bằng:
```bash
./run_bot.sh
```

Bot sẽ:
- Tự động lấy thông tin bot từ Zalo API
- Hiển thị tên, ID và tài khoản của bot
- Bắt đầu lắng nghe tin nhắn

## 💬 Cách Sử Dụng

1. Bắt đầu trò chuyện với bot của bạn trên Zalo
2. Gửi link Shopee bất kỳ và bot sẽ tự động chuyển thành link tiếp thị liên kết
3. Nếu gửi tin nhắn không phải link, bot sẽ thông báo chức năng hiện tại

### Định Dạng Link Hỗ Trợ

Bot hỗ trợ các định dạng link Shopee sau:
- `https://vn.shp.ee/xxxxxx`
- `https://shope.ee/xxxxxx`
- `https://s.shopee.vn/...`
- `https://shopee.vn/...`
- `https://[subdomain].shopee.[domain]/...`

### Sử Dụng Trong Nhóm Chat

Nếu bạn thêm bot vào nhóm:
- Mention bot bằng cách sử dụng `@TênBot` (ví dụ: `@Bot Của Khoa`) để thu hút sự chú ý
- Bot chỉ phản hồi khi được mention trong nhóm
- Tên bot sẽ được hiển thị khi bot khởi động

## 🛠️ Cài Đặt Thủ Công (Tùy Chọn)

Nếu bạn muốn thiết lập thủ công:

```bash
# Tạo virtual environment với Python 3.14
python3.14 -m venv .venv

# Kích hoạt virtual environment
source .venv/bin/activate  # Trên macOS/Linux
# hoặc
.venv\Scripts\activate     # Trên Windows

# Nâng cấp pip
pip install --upgrade pip

# Cài đặt dependencies
pip install -r requirements.txt

# Chạy bot
python bot.py
```

## 📦 Dependencies

- `python-zalo-bot` - Framework Zalo bot với hỗ trợ async
- `python-dotenv` - Quản lý biến môi trường
- `httpx` - HTTP client cho async requests

## 🔄 Cập Nhật Dependencies

Khi thêm hoặc cập nhật dependencies trong `requirements.txt`:

```bash
./setup.sh
```

Script sẽ hỏi bạn có muốn tạo lại virtual environment hay không.

## 🔧 Khắc Phục Sự Cố

### Bot không phản hồi
- Kiểm tra xem `ZALO_BOT_TOKEN` của bạn có đúng không
- Xác minh bot đang chạy (`./run_bot.sh`)
- Kiểm tra token có định dạng: `bot_id:secret_key`

### Lỗi "Failed to fetch bot info"
- Đảm bảo `ZALO_BOT_TOKEN` bao gồm cả ID và secret key
- Kiểm tra kết nối internet
- Token phải hợp lệ và bot phải được kích hoạt trên Zalo

### Link không chuyển đổi được
- Kiểm tra xem `SHOPEE_AFFILIATE_ID` của bạn có đúng không
- Đảm bảo link Shopee hợp lệ
- Kiểm tra kết nối internet

### Lỗi Python version
Nếu gặp lỗi `AttributeError: 'Bot' object has no attribute '_bot_user'`:
- Kiểm tra lại phiên bản Python
- Đảm bảo cài đặt đầy đủ dependencies

### Lỗi permission denied khi chạy script
Làm cho script có thể thực thi:
```bash
chmod +x setup.sh run_bot.sh
```

## 📝 Ghi Chú

- Bot tự động lấy tên hiển thị từ Zalo API khi khởi động
- Trong nhóm chat, bot chỉ phản hồi khi được mention
- Bot tự động chuyển đổi link Shopee thành link tiếp thị liên kết

## 🆘 Hỗ Trợ

Để được hỗ trợ về:
- **Zalo Bot**: Truy cập [Tài liệu Zalo Bot](https://bot.zapps.me/docs/)
- **Shopee Affiliate**: Truy cập [Shopee Affiliate](https://affiliate.shopee.vn/)

---

Chúc bạn trò chuyện vui vẻ! 🎉

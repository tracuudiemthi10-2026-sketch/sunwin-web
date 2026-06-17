--[[
  SUN.WIN - THÊM TÀI KHOẢN MINH123 VÀO DATABASE
  Code SQL và Python để chèn tài khoản mới với số dư 1,000,000,000 VND
--]]

-- PHẦN 1: SQL INSERT (chạy trực tiếp trong SQLite3)
INSERT INTO users (username, password, balance) 
VALUES ('minh123', 'minh2k11', 1000000000);

-- PHẦN 2: Python Script (thêm tài khoản qua code)
import sqlite3
import hashlib

def add_user(username, password, balance):
    conn = sqlite3.connect('sunwin.db')
    c = conn.cursor()
    # Kiểm tra user đã tồn tại chưa
    c.execute('SELECT id FROM users WHERE username = ?', (username,))
    if c.fetchone():
        print(f"User {username} đã tồn tại!")
        conn.close()
        return False
    # Mã hóa mật khẩu (nếu cần - ở đây giữ plaintext để demo)
    # hashed = hashlib.sha256(password.encode()).hexdigest()
    c.execute('INSERT INTO users (username, password, balance) VALUES (?, ?, ?)',
              (username, password, balance))
    conn.commit()
    print(f"Đã thêm user {username} với số dư {balance} VND")
    conn.close()
    return True

# Thực thi
add_user('minh123', 'minh2k11', 1000000000)

-- PHẦN 3: API Endpoint cho Flask (thêm user qua HTTP)
@app.route('/api/add_user', methods=['POST'])
def api_add_user():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    balance = data.get('balance', 1000)
    if not username or not password:
        return jsonify({'error': 'Thiếu username hoặc password'}), 400
    conn = sqlite3.connect('sunwin.db')
    c = conn.cursor()
    c.execute('SELECT id FROM users WHERE username = ?', (username,))
    if c.fetchone():
        conn.close()
        return jsonify({'error': 'User đã tồn tại'}), 400
    c.execute('INSERT INTO users (username, password, balance) VALUES (?, ?, ?)',
              (username, password, balance))
    conn.commit()
    conn.close()
    return jsonify({'status': 'ok', 'message': f'Đã tạo user {username} với số dư {balance}'})

-- PHẦN 4: File batch để chạy nhanh (add_user.bat)
@echo off
echo Đang thêm tài khoản minh123...
python -c "import sqlite3; conn=sqlite3.connect('sunwin.db'); c=conn.cursor(); c.execute('INSERT OR IGNORE INTO users (username, password, balance) VALUES (?,?,?)', ('minh123','minh2k11',1000000000)); conn.commit(); conn.close(); print('Done!')"
pause

-- PHẦN 5: Kiểm tra tài khoản trong database
def check_user(username):
    conn = sqlite3.connect('sunwin.db')
    c = conn.cursor()
    c.execute('SELECT id, username, balance FROM users WHERE username = ?', (username,))
    row = c.fetchone()
    conn.close()
    if row:
        print(f"ID: {row[0]}, User: {row[1]}, Số dư: {row[2]:,} VND")
    else:
        print("Không tìm thấy user")
# check_user('minh123')

-- PHẦN 6: Sửa login để cho phép đăng nhập bằng tài khoản mới
@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username', 'demo')
    password = data.get('password', '123456')
    conn = sqlite3.connect('sunwin.db')
    c = conn.cursor()
    c.execute('SELECT id, password FROM users WHERE username = ?', (username,))
    row = c.fetchone()
    if not row:
        # Tạo user mới nếu chưa tồn tại (cho demo)
        c.execute('INSERT INTO users (username, password, balance) VALUES (?, ?, ?)',
                  (username, password, 1000))
        conn.commit()
        user_id = c.lastrowid
    else:
        user_id = row[0]
        # Nếu cần check password: if row[1] != hashlib.sha256(password.encode()).hexdigest(): return...
    conn.close()
    session['user_id'] = user_id
    session['username'] = username
    return jsonify({'status': 'ok', 'user_id': user_id, 'username': username})

-- PHẦN 7: Frontend - Thêm form đăng nhập để dùng tài khoản minh123
<!-- Thêm vào index.html trước #app -->
<div id="loginArea">
    <input type="text" id="loginUser" placeholder="Tên đăng nhập" value="minh123">
    <input type="password" id="loginPass" placeholder="Mật khẩu" value="minh2k11">
    <button id="loginBtn">Đăng nhập</button>
    <span id="loginStatus"></span>
</div>

-- PHẦN 8: JavaScript cho login (thêm vào app.js)
document.getElementById('loginBtn').addEventListener('click', function() {
    const user = document.getElementById('loginUser').value;
    const pass = document.getElementById('loginPass').value;
    fetch('/api/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ username: user, password: pass })
    })
    .then(r => r.json())
    .then(data => {
        if (data.status === 'ok') {
            document.getElementById('loginStatus').textContent = 'Đăng nhập thành công!';
            document.getElementById('loginStatus').style.color = '#2ecc71';
            // Cập nhật số dư
            fetchBalance();
        } else {
            document.getElementById('loginStatus').textContent = 'Lỗi đăng nhập!';
            document.getElementById('loginStatus').style.color = '#e74c3c';
        }
    });
});

function fetchBalance() {
    fetch('/api/balance')
        .then(r => r.json())
        .then(data => {
            if (data.balance !== undefined) {
                state.balance = data.balance;
                updateUI();
            }
        });
}

-- GHI CHÚ SỬ DỤNG:
-- 1. Chạy lại server.py sau khi thêm các route và code mới
-- 2. Mở trình duyệt, đăng nhập với minh123 / minh2k11
-- 3. Số dư sẽ hiển thị 1,000,000,000 VND
-- 4. Có thể đặt cược và chơi bình thường

print("ĐÃ THÊM TÀI KHOẢN minh123 VỚI 1,000,000,000 VND")

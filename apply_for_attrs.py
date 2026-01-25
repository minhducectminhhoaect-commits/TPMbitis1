
def apply_for_attrs():
    with open('index.html', 'r', encoding='utf-8') as f:
        content = f.read()

    replacements = [
        ('<label class="input-label">Nhân Viên:', '<label for="a-tech" class="input-label">Nhân Viên:'),
        ('<label class="input-label">Thời gian đến:', '<label for="a-time" class="input-label">Thời gian đến:'),
        ('<label class="input-label">Giờ sửa xong:', '<label for="f-time" class="input-label">Giờ sửa xong:'),
        ('<label class="input-label">Mã Máy Thay Thế:', '<label for="c-new-msts" class="input-label">Mã Máy Thay Thế:'),
    ]

    for old, new in replacements:
        if old in content:
            content = content.replace(old, new)
        else:
            print(f"Warning: Could not find '{old}'")

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(content)

if __name__ == "__main__":
    apply_for_attrs()

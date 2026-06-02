hashtags_list = []
description = ""

while True:
    print("\n===== HỆ THỐNG KIỂM DUYỆT VIDEO TIKTOK =====")
    print("1. Nhập dữ liệu và xem báo cáo")
    print("2. Chuẩn hóa tên tài khoản")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát")
    choice = input("Nhập lựa chọn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ!")
        continue
    choice = int(choice)
    if choice < 1 or choice > 5:
        print("Vui lòng chọn từ 1 đến 5!")
        continue

    if choice == 1:
        username = input("Nhập tên tài khoản: ")
        title = input("Nhập tiêu đề video: ")
        description = input("Nhập mô tả video: ")
        hashtags = input("Nhập hashtag (cách nhau bởi dấu phẩy): ")
        if username.strip() == "":
            print("Tên tài khoản không được rỗng")
            continue
        if description.strip() == "":
            print("Mô tả video không được rỗng")
            continue
        username_clean = username.strip()
        title_clean = title.strip().title()
        description_clean = description.strip()

        words = description_clean.split()
        word_count = len(words)

        hashtags_list = [tag.strip() for tag in hashtags.split(",") if tag.strip() != ""]

        print("\n--- KẾT QUẢ ---")
        print("Username:", username_clean)
        print("Title:", title_clean)
        print("Description:", description_clean)
        print("Độ dài:", len(description_clean))
        print("Số từ:", word_count)
        print("Hashtags:", hashtags_list)
        print("Số hashtag:", len(hashtags_list))
        print("Lower:", description_clean.lower())
        print("Upper:", description_clean.upper())

    elif choice == 2:
        username = input("Nhập username: ")

        if username.strip() == "":
            print("Tên tài khoản không được rỗng")
            continue

        normalized = "@" + username.strip().lower()

        print("Trước:", username)
        print("Sau:", normalized)

    elif choice == 3:
        tag = input("Nhập hashtag: ")

        if tag == "":
            print("Hashtag không được rỗng")
        elif not tag.startswith("#"):
            print("Hashtag phải bắt đầu bằng #")
        elif " " in tag:
            print("Hashtag không được chứa khoảng trắng")
        elif len(tag) < 2:
            print("Hashtag quá ngắn")
        elif not tag[1:].replace("_", "").isalnum():
            print("Hashtag chỉ chứa chữ, số hoặc _")
        else:
            print("Hashtag hợp lệ")
            hashtags_list.append(tag)

    elif choice == 4:
        if description.strip() == "":
            print("Chưa có mô tả để xử lý")
            continue

        find_word = input("Nhập từ khóa cần tìm: ")
        replace_word = input("Nhập từ thay thế: ")

        count = description.count(find_word)

        if count == 0:
            print("Không tìm thấy từ khóa")
        else:
            new_description = description.replace(find_word, replace_word)
            print("Mô tả mới:", new_description)
            print("Số lần xuất hiện:", count)

    elif choice == 5:
        print("Thoát chương trình")
        break
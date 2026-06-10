import logging

logging.basicConfig(
    filename="tournament_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)
matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]
def display_matches(match_list):
    logging.info("User viewed the match list.")
    if match_list == []:
        print("Hiện chưa có trận đấu nào trong giải đấu")
    else:
        print("---LỊCH THI ĐẤU & KẾT QUẢ---")
        print(f"{'Mã trận':<8} | {'Đội A':<8} | {'Đội B':<8} | {'Tỷ số':<8} | {'Trạng thái':<15}")
        print("="*60)

        for match in match_list:
            try: 
                score = f"{match['score_a']}-{match['score_b']}"
                print(f"{match['match_id']:<8} | {match['team_a']:<8} | {match['team_b']:<8} | {score:<8} | {match['status']:<15}")
            except KeyError as error:
                logging.error(f"Missing key in match data: {error}")
                print("Dữ liệu không hợp lệ")
def add_match(match_list):
    print("---THÊM TRẬN ĐẤU MỚI---")
    input_id = input("Nhập mã trận đấu: ").strip().upper()
    if input_id == "":
        print("Mã trận đấu không được để trống")
        logging.warning(
            "User tried to add a match with empty match ID."
        )
        return
    for match in match_list:
        if input_id == match['match_id']:
            print("Mã Trận đấu đã tồn tại")
            logging.warning(
                "Match ID already exists."
            )
            return
    team_a = input("Nhập tên đội A: ").strip()
    team_b = input("Nhập tên đội B: ").strip()
    if team_a == "" or team_b == "":
        print("Tên đội không được để trống")
        logging.warning(
            "User tried to add a match with empty team name."
        )
        return
    new_match = {
        "match_id":input_id,
        "team_a":team_a,
        "team_b":team_b,
        "score_a":0,
        "score_b":0,
        "status":"Pending"
    }
    match_list.append(new_match)
    print("Thêm trận đấu thành công")
    logging.info(
        "Match add successfully"
    )
def determine_winner(match):
    if match["status"] == "Pending":
        return "Not Started"

    if match["score_a"] > match["score_b"]:
        return match["team_a"]

    elif match["score_b"] > match["score_a"]:
        return match["team_b"]

    return "Draw"


def get_valid_score(team):
    while True:
        try:
            score = int(input(f"Nhập điểm {team}: "))

            if score < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                logging.error(f"Negative score input detected: {score}")
                continue

            return score

        except ValueError as error:
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Invalid score input. Error: {error}")


def update_score(match_list):
    print("---CẬP NHẬT TỈ SỐ TRẬN ĐẤU---")
    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip().upper()
    target_match = None
    for match in match_list:
        if match["match_id"] == match_id:
            target_match = match
            break
    if target_match is None:
        print(f"Không tìm thấy trận đấu mang mã {match_id}.")
        logging.warning(f"User tried to update non-existing match {match_id}")
        return
    print(f"\nTrận đấu: {target_match['team_a']} vs {target_match['team_b']} ({target_match['status']})")
    score_a = get_valid_score("Đội A")
    score_b = get_valid_score("Đội B")

    target_match["score_a"] = score_a
    target_match["score_b"] = score_b

    if score_a == 0 and score_b == 0:

        confirm = input("Tỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): ").lower()
        if confirm == "y":
            target_match["status"] = "Completed"
        else:
            target_match["status"] = "Pending"
    else:
        target_match["status"] = "Completed"

    print(f"Thành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    logging.info(f"Match {match_id} score updated successfully")


def generate_report(match_list):
    print("---BÁO CÁO THỐNG KÊ GIẢI ĐẤU---")
    completed_count = 0
    for match in match_list:
        if match["status"] == "Completed":
            winner = determine_winner(match)
            print(f"{match['match_id']}: {match['team_a']} {match['score_a']}-{match['score_b']} {match['team_b']} | Kết quả: {winner}")
            completed_count += 1
    if completed_count == 0:
        print("Chưa có trận đấu nào hoàn thành.")

    print(f"\nTổng số trận đã hoàn thành: {completed_count}")

    logging.info("User generated tournament report.")
def main():

    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
        print("1. Hiển thị lịch thi đấu & kết quả")
        print("2. Thêm trận đấu mới")
        print("3. Cập nhật tỉ số trận đấu")
        print("4. Báo cáo thống kê")
        print("5. Thoát chương trình")

        choice = input("Chọn chức năng: ")

        match choice:
            case '1':
                display_matches(matches)

            case '2':
                add_match(matches)

            case '3':
                update_score(matches)

            case '4':
                generate_report(matches)

            case '5':
                logging.info("Tournament management system closed.")
                print("Thoát chương trình")
                break

            case _:
                print("Lỗi. Vui lòng chọn đúng định dạng")
                logging.warning("Invalid menu choice selected")
main()
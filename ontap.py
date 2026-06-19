class Student:
    def __init__(self, id, name, theory_score, practice_score, project_score):
        self.__id = id
        self.__name = name
        self.__theory_score = theory_score
        self.__practice_score = practice_score
        self.__project_score = project_score
        self.__final_score = 0
        self.__academic_rank = ""

    @property
    def id(self):
        return self.__id

    @property
    def name(self):
        return self.__name

    @property
    def theory_score(self):
        return self.__theory_score

    @property
    def practice_score(self):
        return self.__practice_score

    @property
    def project_score(self):
        return self.__project_score

    @property
    def final_score(self):
        return self.__final_score

    @property
    def academic_rank(self):
        return self.__academic_rank

    def update_theory_score(self, theory_score):
        self.__theory_score = theory_score

    def update_practice_score(self, practice_score):
        self.__practice_score = practice_score

    def update_project_score(self, project_score):
        self.__project_score = project_score

    def calculate_final_score(self):
        self.__final_score = (
            self.__theory_score * 0.2
            + self.__practice_score * 0.3
            + self.__project_score * 0.5
        )

    def classify_academic_rank(self):
        if self.__final_score >= 8.5:
            self.__academic_rank = "Giỏi"
        elif self.__final_score >= 7:
            self.__academic_rank = "Khá"
        elif self.__final_score >= 5:
            self.__academic_rank = "Trung bình"
        else:
            self.__academic_rank = "Yếu"


class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self):
        try:
            stu_id = input("Nhập mã SV: ").strip()

            if not stu_id:
                print("Mã SV không được để trống")
                return

            for stu in self.students:
                if stu.id == stu_id:
                    print("Mã SV đã tồn tại")
                    return

            stu_name = input("Nhập họ tên: ").strip()

            if not stu_name:
                print("Tên SV không được để trống")
                return

            theory_score = float(input("Nhập điểm lý thuyết: "))
            practice_score = float(input("Nhập điểm thực hành: "))
            project_score = float(input("Nhập điểm đồ án: "))

            if not (0 <= theory_score <= 10):
                print("Điểm lý thuyết không hợp lệ")
                return

            if not (0 <= practice_score <= 10):
                print("Điểm thực hành không hợp lệ")
                return

            if not (0 <= project_score <= 10):
                print("Điểm đồ án không hợp lệ")
                return

            student = Student(
                stu_id,
                stu_name,
                theory_score,
                practice_score,
                project_score
            )

            student.calculate_final_score()
            student.classify_academic_rank()

            self.students.append(student)

            print("Thêm sinh viên thành công")

        except ValueError:
            print("Điểm phải là số")

    def show_all(self):
        if not self.students:
            print("Danh sách sinh viên trống")
            return

        print("-" * 110)

        print(
            f"{'Mã SV':<10}"
            f"{'Họ tên':<25}"
            f"{'LT':<10}"
            f"{'TH':<10}"
            f"{'ĐA':<10}"
            f"{'Tổng kết':<15}"
            f"{'Học lực':<15}"
        )

        print("-" * 110)

        for stu in self.students:
            print(
                f"{stu.id:<10}"
                f"{stu.name:<25}"
                f"{stu.theory_score:<10.1f}"
                f"{stu.practice_score:<10.1f}"
                f"{stu.project_score:<10.1f}"
                f"{stu.final_score:<15.2f}"
                f"{stu.academic_rank:<15}"
            )

    def update_student(self):
        stu_id = input("Nhập mã SV cần cập nhật: ")

        for stu in self.students:
            if stu.id == stu_id:
                try:
                    theory_score = float(input("Nhập điểm lý thuyết mới: "))
                    practice_score = float(input("Nhập điểm thực hành mới: "))
                    project_score = float(input("Nhập điểm đồ án mới: "))

                    if not (0 <= theory_score <= 10):
                        print("Điểm không hợp lệ")
                        return

                    if not (0 <= practice_score <= 10):
                        print("Điểm không hợp lệ")
                        return

                    if not (0 <= project_score <= 10):
                        print("Điểm không hợp lệ")
                        return

                    stu.update_theory_score(theory_score)
                    stu.update_practice_score(practice_score)
                    stu.update_project_score(project_score)

                    stu.calculate_final_score()
                    stu.classify_academic_rank()

                    print("Cập nhật thành công")
                    return

                except ValueError:
                    print("Điểm phải là số")
                    return

        print("Không tìm thấy sinh viên")

    def delete_student(self):
        stu_id = input("Nhập mã SV cần xóa: ")

        for stu in self.students:
            if stu.id == stu_id:
                choice = input(
                    "Bạn có chắc muốn xóa sinh viên này không? (Y/N): "
                )

                if choice.lower() == "y":
                    self.students.remove(stu)
                    print("Xóa thành công")

                elif choice.lower() == "n":
                    print("Đã hủy thao tác")

                return

        print("Không tìm thấy sinh viên")

    def search_student(self):
        keyword = input("Nhập tên cần tìm: ").lower()

        found_students = []

        for stu in self.students:
            if keyword in stu.name.lower():
                found_students.append(stu)

        if not found_students:
            print("Không tìm thấy sinh viên phù hợp")
            return

        print("-" * 110)

        print(
            f"{'Mã SV':<10}"
            f"{'Họ tên':<25}"
            f"{'LT':<10}"
            f"{'TH':<10}"
            f"{'ĐA':<10}"
            f"{'Tổng kết':<15}"
            f"{'Học lực':<15}"
        )

        print("-" * 110)

        for stu in found_students:
            print(
                f"{stu.id:<10}"
                f"{stu.name:<25}"
                f"{stu.theory_score:<10.1f}"
                f"{stu.practice_score:<10.1f}"
                f"{stu.project_score:<10.1f}"
                f"{stu.final_score:<15.2f}"
                f"{stu.academic_rank:<15}"
            )


def menu():
    print("\n================ MENU ================")
    print("1. Hiển thị danh sách sinh viên")
    print("2. Thêm sinh viên mới")
    print("3. Cập nhật thông tin sinh viên")
    print("4. Xóa sinh viên")
    print("5. Tìm kiếm sinh viên theo tên")
    print("6. Thoát")
    print("======================================")


def main():
    manager = StudentManager()

    while True:
        menu()

        choice = input("Nhập lựa chọn của bạn: ")

        if choice == "1":
            manager.show_all()

        elif choice == "2":
            manager.add_student()

        elif choice == "3":
            manager.update_student()

        elif choice == "4":
            manager.delete_student()

        elif choice == "5":
            manager.search_student()

        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý học tập!")
            break

        else:
            print("Lựa chọn không hợp lệ")


main()

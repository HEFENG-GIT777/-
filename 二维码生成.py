import qrcode
from PIL import Image
import os

# 保存二维码的文件夹
SAVE_FOLDER = "qrcode_img"

def init_folder():
    """初始化保存文件夹，不存在则创建"""
    if not os.path.exists(SAVE_FOLDER):
        os.mkdir(SAVE_FOLDER)
        print(f"✅ 已创建图片保存目录：{SAVE_FOLDER}")

def create_qr_code(content, img_name, size=10, border=2):
    """
    生成单个二维码
    :param content: 二维码承载内容（文本/网址）
    :param img_name: 保存的图片文件名
    :param size: 二维码像素大小
    :param border: 二维码边框宽度
    :return: 成功返回True，失败返回False
    """
    try:
        # 配置二维码参数
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=size,
            border=border,
        )
        qr.add_data(content)
        qr.make(fit=True)

        # 生成图片并保存
        img = qr.make_image(fill_color="black", back_color="white")
        save_path = os.path.join(SAVE_FOLDER, f"{img_name}.png")
        img.save(save_path)
        print(f"✅ 二维码生成成功！保存路径：{save_path}")
        return True
    except Exception as e:
        print(f"❌ 生成失败：{str(e)}")
        return False

def single_qr():
    """生成单个二维码"""
    print("\n===== 生成单个二维码 =====")
    content = input("请输入网址/文字内容：").strip()
    if not content:
        print("❌ 内容不能为空！")
        return

    try:
        size = int(input("请输入二维码大小(推荐5~20)："))
        border = int(input("请输入边框宽度(推荐1~5)："))
    except ValueError:
        print("⚠️ 输入非数字，将使用默认参数")
        size = 10
        border = 2

    img_name = input("请设置图片文件名(无需后缀)：").strip()
    if not img_name:
        img_name = "default_qr"

    create_qr_code(content, img_name, size, border)

def batch_qr():
    """批量生成二维码"""
    print("\n===== 批量生成二维码 =====")
    try:
        count = int(input("请输入需要生成的二维码数量："))
        if count <= 0:
            print("❌ 数量必须大于0！")
            return
    except ValueError:
        print("❌ 请输入合法数字！")
        return

    for i in range(1, count + 1):
        print(f"\n----- 第 {i} 个二维码 -----")
        content = input("内容：").strip()
        if not content:
            print("内容为空，跳过当前")
            continue
        name = f"batch_qr_{i}"
        create_qr_code(content, name)

def view_file_list():
    """查看已生成的二维码图片"""
    print("\n===== 已生成二维码列表 =====")
    if not os.path.exists(SAVE_FOLDER):
        print("暂无二维码图片")
        return
    file_list = os.listdir(SAVE_FOLDER)
    if not file_list:
        print("文件夹内暂无文件")
        return
    for idx, file in enumerate(file_list, 1):
        print(f"{idx}. {file}")

def main_menu():
    """主菜单"""
    init_folder()
    print("=" * 40)
    print("      简易二维码生成工具")
    print("=" * 40)
    while True:
        print("\n【功能菜单】")
        print("1. 生成单个二维码")
        print("2. 批量生成二维码")
        print("3. 查看已生成图片")
        print("0. 退出程序")
        try:
            choice = int(input("请选择功能编号："))
            if choice == 1:
                single_qr()
            elif choice == 2:
                batch_qr()
            elif choice == 3:
                view_file_list()
            elif choice == 0:
                print("\n👋 程序已退出，再见！")
                break
            else:
                print("⚠️ 请输入 0~3 之间的有效编号！")
        except ValueError:
            print("❌ 输入错误，请输入数字！")

if __name__ == "__main__":
    main_menu()
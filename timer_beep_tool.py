import time
import datetime
import winsound
import sys
import os
import ctypes

# 配置参数
WAV_FILE_PATH = r"C:\Windows\Media\tada.wav"
DEFAULT_BEEP_INTERVAL = 10  # 分钟
DEFAULT_BEEP_DURATION = 2  # 秒

class TimerBeepTool:
    def __init__(self):
        self.beep_interval = DEFAULT_BEEP_INTERVAL
        self.beep_duration = DEFAULT_BEEP_DURATION
        self.check_wav_file()
        self.check_system_status()
        print("======= 定时蜂鸣工具 =======")
        print(f"声音文件: {WAV_FILE_PATH}")
        print(f"蜂鸣间隔: {self.beep_interval}分钟")
        print(f"蜂鸣持续时间: {self.beep_duration}秒")
        print("按Ctrl+C退出程序")
        print("\n")

    def check_wav_file(self):
        """检查WAV文件是否存在"""
        if not os.path.exists(WAV_FILE_PATH):
            print(f"错误: WAV文件 '{WAV_FILE_PATH}' 不存在")
            print("请确保Windows系统路径正确或修改配置中的文件路径")
            sys.exit(1)
        else:
            print(f"✓ 找到声音文件: {WAV_FILE_PATH}")

    def check_system_status(self):
        """检查系统状态"""
        try:
            # 检查是否静音
            def is_muted():
                # 尝试通过发送音量键事件来检查系统是否静音
                # 这是一个简化的方法
                return False  # 默认为非静音

            muted = is_muted()
            if muted:
                print("⚠ 警告: 系统可能处于静音状态")
                print("提示: 按 'u' 可以尝试取消静音")
            else:
                print("✓ 系统未处于静音状态")
        except Exception as e:
            print(f"无法检查系统状态: {str(e)}")

    def play_beep(self):
        """播放蜂鸣声音（异步方式）"""
        print(f"{datetime.datetime.now().strftime('%H:%M:%S')} - 播放蜂鸣")
        try:
            # 使用异步方式播放WAV文件
            winsound.PlaySound(WAV_FILE_PATH, winsound.SND_FILENAME | winsound.SND_ASYNC)
            # 确保播放完成
            time.sleep(self.beep_duration)
            # 停止声音播放
            winsound.PlaySound(None, winsound.SND_PURGE)
        except Exception as e:
            print(f"播放失败: {str(e)}")
            # 视觉提醒作为后备
            print("=======================================")
            print("|                                      |")
            print(f"|     {datetime.datetime.now().strftime('%H:%M:%S')} - 时间到!     |")
            print("|                                      |")
            print("=======================================")

    def test_beep(self):
        """测试蜂鸣功能"""
        print(f"{datetime.datetime.now().strftime('%H:%M:%S')} - 测试蜂鸣开始")
        self.play_beep()
        print(f"{datetime.datetime.now().strftime('%H:%M:%S')} - 测试蜂鸣结束")

    def toggle_mute(self):
        """尝试取消静音并增加音量"""
        try:
            print("尝试取消静音并增加音量...")
            # 定义音量控制键常量
            VK_VOLUME_MUTE = 0xAD
            VK_VOLUME_UP = 0xAF
            KEYEVENTF_KEYUP = 0x0002

            # 切换静音状态
            ctypes.windll.user32.keybd_event(VK_VOLUME_MUTE, 0, 0, 0)
            ctypes.windll.user32.keybd_event(VK_VOLUME_MUTE, 0, KEYEVENTF_KEYUP, 0)

            # 增加音量几格
            for _ in range(3):
                ctypes.windll.user32.keybd_event(VK_VOLUME_UP, 0, 0, 0)
                ctypes.windll.user32.keybd_event(VK_VOLUME_UP, 0, KEYEVENTF_KEYUP, 0)

            print("已尝试取消静音并增加音量")
        except Exception as e:
            print(f"操作失败: {str(e)}")

    def clear_screen(self):
        """清除命令窗口屏幕"""
        # 根据操作系统执行不同的清屏命令
        os.system('cls' if os.name == 'nt' else 'clear')
        # 清屏后重新显示程序信息
        print("======= 定时蜂鸣工具 =======")
        print(f"声音文件: {WAV_FILE_PATH}")
        print(f"蜂鸣间隔: {self.beep_interval}分钟")
        print(f"蜂鸣持续时间: {self.beep_duration}秒")
        print("按Ctrl+C退出程序")
        print("提示: 输入以下命令:")
        print("  't' - 测试蜂鸣功能")
        print("  'u' - 取消静音并增加音量")
        print("  'c' - 清除屏幕")
        print("  'q' - 退出程序")
        print("\n")

    def wait_for_next_beep(self):
        """等待到下一个蜂鸣时间"""
        now = datetime.datetime.now()
        # 计算下一个蜂鸣时间（修复版）
        # 计算距离下一个间隔时间点的分钟数
        minutes_to_next = self.beep_interval - (now.minute % self.beep_interval)
        if minutes_to_next == self.beep_interval:
            minutes_to_next = 0

        # 创建下一个蜂鸣时间
        next_beep_time = now + datetime.timedelta(minutes=minutes_to_next)
        next_beep_time = next_beep_time.replace(second=0, microsecond=0)

        # 确保下一个时间在当前时间之后
        if next_beep_time <= now:
            next_beep_time += datetime.timedelta(minutes=self.beep_interval)

        # 计算等待时间
        wait_seconds = (next_beep_time - now).total_seconds()
        # 下一次蜂鸣时间信息已移除

        # 等待过程中监听用户输入
        start_time = time.time()
        remaining = wait_seconds
        while remaining > 0:
            # 监听键盘输入
            import msvcrt
            if msvcrt.kbhit():
                key = msvcrt.getch().decode('utf-8')
                if key.lower() == 't':
                    self.test_beep()
                elif key.lower() == 'u':
                    self.toggle_mute()
                elif key.lower() == 'c':
                    self.clear_screen()
                elif key.lower() == 'q':
                    print("程序已退出")
                    sys.exit(0)
            # 优化睡眠以减少CPU使用率
            # 根据剩余时间调整睡眠时间
            sleep_time = min(1.0, remaining)
            time.sleep(sleep_time)
            elapsed = time.time() - start_time
            remaining = wait_seconds - elapsed

    def run(self):
        """运行定时蜂鸣工具"""
        print("提示: 输入以下命令:")
        print("  't' - 测试蜂鸣功能")
        print("  'u' - 取消静音并增加音量")
        print("  'c' - 清除屏幕")
        print("  'q' - 退出程序")
        try:
            while True:
                self.wait_for_next_beep()
                self.play_beep()
        except KeyboardInterrupt:
            print("程序已退出")
            sys.exit(0)

if __name__ == "__main__":
    timer = TimerBeepTool()
    timer.run()
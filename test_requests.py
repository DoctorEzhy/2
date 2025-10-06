import subprocess

def run_cmd(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(f"> {cmd}")
    print(result.stdout)

run_cmd("get_tpl --customer=John Smith --дата_заказа=27.05.2025")
run_cmd("get_tpl --f_name1=aaa@bbb.ru --f_name2=27.05.2025")
run_cmd("get_tpl --tumba=27.05.2025 --yumba=+7 903 123 45 78")
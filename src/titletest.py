import json

if __name__ == '__main__':
    info = {
        "scene": "汇报材料",
        "basic_info" : {
            "汇报人身份背景": "公司总经理",
            "汇报主题": "AI赋能",
            "汇报要点": "1、 AI现在能做一些重复性和辅助性的工作，也能做一些创造性的工作，只是创造性暂时难以控制； 2、要学会利用AI提升工作效率",
            "汇报对象": "全体员工",
        }
    }

    json_str = json.dumps(info)
    print(json_str)
logo_meal = "https://example.com/meal.png"  # 챗봇 카드 이미지 주소
logo_timetable = "https://example.com/timetable.png"  # 챗봇 카드 이미지 주소

logo_main = "https://example.com/main.png"  # 챗봇 카드 이미지 주소
def help():
    responseBody = {
        "version": "2.0",
        "template": {
            "outputs": [
                {   
                     "itemCard": {
                        "profile": {
                            "imageUrl": logo_main,
                            "title": "급식톡"
                        },
                        "title": "도움말입니다\n",
                        "description": "도움말회색작은폰트",
                        "itemList": [{}],
                        "buttons": [
                        ]
                    }
                },
            ],
        }
    }
    return responseBody

def empty():
    responseBody = {
        "version": "2.0",
        "template": {
            "outputs": [
            ],
        }
    }
    return responseBody

def errormsg(msg):
    responseBody = {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                     "simpleText": {
                        "text": msg
                    }
                }
            ],
        }
    }
    return responseBody

def error():
    responseBody = {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                     "simpleText": {
                        "text": "ERROR. 관리자에게 문의하세요."
                    }
                }
            ],
        }
    }
    return responseBody

def unregistered():
    responseBody = {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                     "simpleText": {
                        "text": "학교가 등록되어 있지 않습니다\n<학교 등록>을 눌러 등록하세요"
                    }
                }
            ],
            "quickReplies": [
                {
                "label": "학교 등록",
                "messageText": "학교 등록",
                "action": "message",
                }
            ]
        }
    }
    return responseBody

def register_error(msg):
    responseBody = {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                     "simpleText": {
                        "text": msg
                    }
                }
            ],
            "quickReplies": [
                {
                "label": "학교 등록",
                "messageText": "학교 등록",
                "action": "message",
                },
                {
                "label": "<취소>",
                "messageText": "취소",
                "action": "message",
                }
            ]
        }
    }
    return responseBody

def register1_item(name, location, link, code2): 
    responseBody = {
        "profile": {
            "imageUrl": str(link)+"/favicon.ico",
            "title": name,
        },
        "title": location,
        "description": "",
        "itemList": [{}],
        "buttons": [
            {
                "messageText": "등록",
                "action": "block",
                "label": "학교 등록",
                "blockId": "<register_block_id>",
                "extra": {
                    "schname" : name,
                    "code2": code2
                }
            },
        ]
    }
    return responseBody

def register1_carousel(items): 
    responseBody = {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                    "carousel": {
                        "type": "itemCard",
                        "items": items
                    }
                }
            ],
            "quickReplies": [
            {
                "label": "<취소>",
                "messageText": "취소",
                "action": "message",
                }
            ]
        }
    }
    return responseBody

def register2(text): 
    responseBody = {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                     "simpleText": {
                        "text": text
                    }
                }
            ],
        }
    }
    return responseBody
#--------------------------------MEAL-------------------------------
def meal(title, menus, name, date):
    responseBody = {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                     "itemCard": {
                        "profile": {
                            "imageUrl": logo_meal,
                            "title": title,         #"XX고등학교 n월 m일 (목) 급식"
                        },
                        "title": menus,             #"건파래밥\n"+"단무지\n"+ ..이뒤로는구버전"국물떡볶이 | ★3.5\n"+"김말이튀김 | ★5.0\n"+"오징어탕수 | ★3.2\n"+"배추김치 | ★3.5\n"+"골드키위주스 | ★3.5",
                        "itemList": [{}],
                        "buttons": [
                            {
                                "messageText": date +" " +name,
                                "action": "message",
                                "label": "상세보기"
                            },
                            {
                            "action": "share",
                            "label": "공유하기"
                            },
                        ],
                        "buttonLayout": "horizontal"
                    }
                }
            ],
        }
    }
    return responseBody

def mealdetail(title, title2, items):
    responseBody = {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                    "carousel": {
                        "type": "listCard",
                        "items": [
                            {
                                "header": {
                                    "title": title,                    #"XX고등학교 n월 m일 (목) 급식"
                                },
                                "items": [
                                    items[0], items[1], items[2], items[3],
                                    
                                    # {
                                    #     "title": "건파래밥 | ★5.0",
                                    #     "description": "아황산류",
                                    #     "imageUrl": "https://t1.daumcdn.net/friends/prod/category/M001_friends_ryan2.jpg",
                                    #     #"link": {
                                    #     #    "web": "https://www.naver.com"
                                    #     #}
                                    # },
                                    # {
                                    #     "title": "단무지 | ★3.2",
                                    #     "description": "아황산류",
                                    #     "imageUrl": "https://t1.daumcdn.net/friends/prod/category/M001_friends_ryan2.jpg",
                                    # },
                                    # {
                                    #     "title": "국물떡볶이 | ★3.5",
                                    #     "description": "난류 대두 밀 아황산류",
                                    #     "imageUrl": "https://t1.daumcdn.net/friends/prod/category/M001_friends_ryan2.jpg",
                                    # },
                                    # {
                                    #     "title": "김말이튀김 | ★5.0",
                                    #     "description": "우유 대두 밀 돼지고기 쇠고기",
                                    #     "imageUrl": "https://t1.daumcdn.net/friends/prod/category/M001_friends_ryan2.jpg",
                                    # }
                                    
                                ]
                            },
                            {
                                "header": {
                                    "title": title2               #"평균 ★4.2 / 922 Kcal"
                                },
                                "items": [
                                    items[4], items[5], items[6], items[7],

                                    
                                    # {
                                    #     "title": "오징어탕수 | ★3.2",
                                    #     "description": "난류 대두 밀 복숭아 아황산류 오징어",
                                    #     "imageUrl": "https://t1.daumcdn.net/friends/prod/category/M001_friends_ryan2.jpg",
                                    # },
                                    # {
                                    #     "title": "배추김치 | ★3.5",
                                    #     "description": "새우",
                                    #     "imageUrl": "https://t1.daumcdn.net/friends/prod/category/M001_friends_ryan2.jpg",
                                    # },
                                    # {
                                    #     "title": "골드키위주스 | ★3.5",
                                    #     "description": "대두 아황산류",
                                    #     "imageUrl": "https://t1.daumcdn.net/friends/prod/category/M001_friends_ryan2.jpg",
                                    # }
                                    

                                ]
                            }
                        ],
                    }
                }
            ]
        }
    }
    return responseBody

def weeksmealcarousel(items):
    responseBody = {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                    "carousel": {
                        "type": "itemCard",
                        "items": items
                    }
                }
            ]
        }
    }
    return responseBody

def mealrating(labels): #labels => list
    responseBody = {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                     "simpleText": {
                        "text": "별점을 줄 메뉴를 선택해주세요."
                    }
                }
            ],
            "quickReplies": labels
            
            #리스트는 파이썬을 통해 구현. 데이터베이스..
            # [
            # {
            #     "label": "임시)메뉴A",
            #     "messageText": "임시)메뉴A",
            #     "action": "block",
            #     "blockId": "<ratemenu_block_id>"
            # },
            # {
            #     "label": "임시)메뉴B",
            #     "messageText": "임시)메뉴B",
            #     "action": "block",
            #     "blockId": "<ratemenu_block_id>"
            # },
            # {
            #     "label": "임시)메뉴C",
            #     "messageText": "임시)메뉴C",
            #     "action": "block",
            #     "blockId": "<ratemenu_block_id>"
            # },
            # ]
        }
    }
    return responseBody

def ratemenu(menu): 
    responseBody = {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                    #카드등으로 메뉴 설명, 사진...
                     "simpleText": {
                        "text": menu+"의 별점을 선택해주세요."
                    }
                }
            ],
            "quickReplies": [{
                "label": "<취소>",
                "messageText": "취소",
                "action": "message",
                },
            {
                "label": "★1",
                "messageText": "★1",
                "action": "block",
                "blockId": "<ratemenuend_block_id>",
                "extra": {
                    "menu": menu,
                    "rate": "1"
                }
            },
            {
                "label": "★2",
                "messageText": "★2",
                "action": "block",
                "blockId": "<ratemenuend_block_id>",
                "extra": {
                    "menu": menu,
                    "rate": "2"
                }
            },
            {
                "label": "★3",
                "messageText": "★3",
                "action": "block",
                "blockId": "<ratemenuend_block_id>",
                "extra": {
                    "menu": menu,
                    "rate": "3"
                }
            },
            {
                "label": "★4",
                "messageText": "★4",
                "action": "block",
                "blockId": "<ratemenuend_block_id>",
                "extra": {
                    "menu": menu,
                    "rate": "4"
                }
            },
            {
                "label": "★5",
                "messageText": "★5",
                "action": "block",
                "blockId": "<ratemenuend_block_id>",
                "extra": {
                    "menu": menu,
                    "rate": "5"
                }
            },
            
            ]
        }
    }
    return responseBody

def ratemenuend(menu, rate):
    responseBody = {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                    #카드등으로 메뉴 설명, 사진...
                     "simpleText": {
                        "text": menu + ": ★" + rate + " 반영되었습니다."
                    }
                }
            ]
        }
    }
    return responseBody
#--------------------------------TIMETABLE-------------------------------
def timetable(title, tables):
    responseBody = {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                     "itemCard": {
                        "profile": {
                            "imageUrl": logo_timetable,
                            "title": title,         #"XX고등학교 X학년 Y반 n월 m일 시간표"
                        },
                        "title": tables,             #"건파래밥 | ★5.0\n"+"단무지 | ★3.2\n"+"국물떡볶이 | ★3.5\n"+"김말이튀김 | ★5.0\n"+"오징어탕수 | ★3.2\n"+"배추김치 | ★3.5\n"+"골드키위주스 | ★3.5",
                        "description": "",
                        "itemList": [{}],
                        "buttons": [
                            {
                            "action": "share",
                            "label": "공유하기"
                            },
                        ],
                        "buttonLayout": "horizontal"
                    }
                }
            ],
        }
    }
    return responseBody
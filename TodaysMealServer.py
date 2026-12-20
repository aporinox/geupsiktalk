from flask import Flask, request
import datetime, time, threading, os, sys, calendar

import NEISapi, SQLUserDBapi, SQLRatingDBapi, ImageLinkParser, SQLImageDBapi
import TodaysMealReturnTemplate as template

app = Flask(__name__)
neisapi = NEISapi.SchoolApi()
userdb = SQLUserDBapi.SQLUserDBapi(os.path.join(os.path.dirname(__file__), 'database', 'user.db'))
ratingdb = SQLRatingDBapi.SQLRatingDBapi(os.path.join(os.path.dirname(__file__), 'database', 'rating.db'))
imglinker = ImageLinkParser.ImageLinkParser()
imagedb = SQLImageDBapi.SQLImageDBapi(os.path.join(os.path.dirname(__file__), 'database', 'imglink.db'))

dateDict = {0: '월', 1:'화', 2:'수', 3:'목', 4:'금', 5:'토', 6:'일'}
mealDict = {0: '조식', 1:'중식', 2:'석식'}
#---------------------도움말--------------------------------

## "도움말"

@app.route('/todayschool/api/help', methods=['POST'])
def help():
    responseBody = template.help()
    return responseBody

#---------------------학교등록--------------------------------

def currentDate(deltaday=0):
    date = datetime.datetime.now() + datetime.timedelta(days=deltaday)
    return date.strftime("%Y%m%d")

def withRating(menu):
    # 별점이 있는 메뉴는 "메뉴 | ★평균" 형식으로 표시
    mean = ratingdb.mean_rating(menu)
    return menu + " | ★" + str(mean) if mean > 0 else menu

def currentWeek(deltaday=0):
    today = datetime.datetime.now() + datetime.timedelta(days=deltaday)
    monday = today - datetime.timedelta(days=today.weekday())
    friday = monday + datetime.timedelta(days=4)
    return [monday.strftime("%Y%m%d"), friday.strftime("%Y%m%d")]

def Weekday(date):
    return dateDict[calendar.weekday(int(date[0:4]),int(date[4:6]),int(date[6:8]))]

## "학교 등록" step1
@app.route('/todayschool/api/register1', methods=['POST'])
def register1():
    body = request.get_json()
    schname = body['action']['params']['학교이름']
    schoolsraw = neisapi.schoolInfo(schname)
    if str(type(schoolsraw)) == "<class 'list'>":
        itemslist = []
        for schoolraw in schoolsraw:
            itemslist.append(template.register1_item(schoolraw['name'], schoolraw['location'], schoolraw['link'], schoolraw['code2']))
        responseBody = template.register1_carousel(itemslist)
    elif str(type(schoolsraw)) == "<class 'str'>":
        responseBody = template.register_error("학교를 찾을 수 없어요\n 다시 시도해주세요")
    else:
        responseBody = template.error()
    return responseBody

## "학교 등록" step2
@app.route('/todayschool/api/register2', methods=['POST'])
def register2():
    body = request.get_json()

    id = body['userRequest']['user']['id']
    grade = body['action']['params']['grade']
    classn = body['action']['params']['classn']
    schname = body['action']['clientExtra']['schname']
    code2 = body['action']['clientExtra']['code2']

    schoolsraw = neisapi.schoolInfo(schname, code2)
    if str(type(schoolsraw)) == "<class 'list'>":
        schname = schoolsraw[0]['name']
        location = schoolsraw[0]['location']
        code1 = schoolsraw[0]['code1']

        classlists = neisapi.classInfo(code1, code2, grade)
        if str(type(classlists)) == "<class 'list'>":
            if classn in classlists:
                if userdb.isExist(id):
                    userdb.update((id, code1, code2, grade, classn))
                else:
                    userdb.insert((id, code1, code2, grade, classn))
                msg = schname + " (" + location + ") " + str(grade) + "학년 "+str(classn)+"반으로 등록되었습니다."
                responseBody = template.register2(msg)
            else:
                responseBody = template.register_error("학년, 반을 찾을 수 없어요\n 다시 시도해주세요")
        elif str(type(classlists)) == "<class 'str'>":
            responseBody = template.register_error("학년, 반을 찾을 수 없어요\n 다시 시도해주세요")
        else:
            responseBody = template.error()

    elif str(type(schoolsraw)) == "<class 'str'>":
        responseBody = template.register_error("학교를 찾을 수 없어요\n 다시 시도해주세요")
    else:
        responseBody = template.error()
    return responseBody

#---------------------급식--------------------------------

## "오늘 급식"
@app.route('/todayschool/api/todaysmeal', methods=['POST'])
def todaysmeal():
    body = request.get_json()
    if not userdb.isExist(body['userRequest']['user']['id']):
        return template.unregistered()
    userInfo = userdb.select(body['userRequest']['user']['id'])
    mealsraw = neisapi.mealServiceDietInfo(userInfo[2], userInfo[3], currentDate(), currentDate())
    responseBodies = template.empty()
    if str(type(mealsraw)) == "<class 'list'>":
        for mealraw in mealsraw:

            title = mealraw['schname'] + " " +  mealraw['date'][4:6] + "월 " + mealraw['date'][6:8] + "일 (" +Weekday(mealraw['date'])+") "+ mealraw['name']  
            menus = ""
            for menuraw in mealraw["menus"]:
                name = withRating(menuraw.split(".")[0])+ "\n"
                menus += name

            menus = menus[:-1]

            responseBody = template.meal(title, menus, mealraw['name'], mealraw['date'])
            responseBodies["template"]["outputs"].append(responseBody["template"]["outputs"][0])
    elif str(type(mealsraw)) == "<class 'str'>":
        responseBodies = template.errormsg("오늘 급식은 없어요")
    else:
        responseBodies = template.error()
    return responseBodies

## "date 조식/중식/석식 상세"
@app.route('/todayschool/api/todaysmealdetail', methods=['POST'])
def todaysmealdetail():
    body = request.get_json()
    if not userdb.isExist(body['userRequest']['user']['id']):
        return template.unregistered()
    userInfo = userdb.select(body['userRequest']['user']['id'])
    menu = body['action']['detailParams']['급식목록']['origin']
    
    try:
        date = body['action']['detailParams']['date']['origin']
        newDate = datetime.datetime.strptime(date,'%Y%m%d')
        ValidDate = True
    except ValueError:
        ValidDate = False
    except KeyError:
        ValidDate = False

    if ValidDate:
        mealcode = 0
        if(menu == "조식"):
            mealcode = 1
        if(menu == "중식"):
            mealcode = 2
        if(menu == "석식"):
            mealcode = 3  

        mealraws = neisapi.mealServiceDietInfo(userInfo[2], userInfo[3], date, date, mealcode)
        if str(type(mealraws)) == "<class 'list'>":
            mealraw = mealraws[0]
            title = mealraw['schname'] + " " +  mealraw['date'][4:6] + "월 " + mealraw['date'][6:8] + "일 (" +Weekday(mealraw['date'])+") "+ mealraw['name']  
            itemslist = []
            for menuraw in mealraw["menus"]:
                split = menuraw.split(".", maxsplit=1)
                url = imagedb.getURL(split[0])
                item = {
                    "title": withRating(split[0]),
                    "description": split[1].replace(".", " "),
                    "imageUrl": url
                    #template.logo_meal, ##각 음식별 이미지 로드
                }
                itemslist.append(item)

            title2 =  mealraw["cal"]

            for i in range (8-len(itemslist)):
                itemslist.append({})

            responseBodies = template.mealdetail(title, title2, itemslist)
        elif str(type(mealraws)) == "<class 'str'>":
            responseBodies = template.errormsg(date[0:4] + "년 " +date[4:6] + "월 " + date[6:8] + "일 " + menu + "은 없어요")
        else:
            responseBodies = template.error()
    else:
        responseBodies = template.errormsg("정확한 날짜를 입력해주세요")
    return responseBodies

## "이번주 급식"
@app.route('/todayschool/api/weeksmeal', methods=['POST'])
def weeksmeal():
    body = request.get_json()
    if not userdb.isExist(body['userRequest']['user']['id']):
        return template.unregistered()
    userInfo = userdb.select(body['userRequest']['user']['id'])
    weekdate = currentWeek()
    responseBodies = template.empty()

    for i in range (3):
        mealsraw = neisapi.mealServiceDietInfo(userInfo[2], userInfo[3], weekdate[0], weekdate[1], i+1)
        itemCards = []
        if str(type(mealsraw)) == "<class 'list'>":
            for mealraw in mealsraw:
                title = mealraw['schname'] + " " +  mealraw['date'][4:6] + "월 " + mealraw['date'][6:8] + "일 (" +Weekday(mealraw['date'])+") "+ mealraw['name']  
                menus = ""
                for menuraw in mealraw["menus"]:
                    name = withRating(menuraw.split(".")[0])+ "\n"
                    menus += name
                menus = menus[:-1]
                itemCard = template.meal(title, menus, mealraw['name'],  mealraw['date'])
                itemCards.append(itemCard["template"]["outputs"][0]["itemCard"])
                responseBody = template.weeksmealcarousel(itemCards)
        elif str(type(mealsraw)) == "<class 'str'>":
            responseBody = template.errormsg("이번주 "+ mealDict[i] + "은 없어요")
        else:
            responseBody = template.error()
        responseBodies["template"]["outputs"].append(responseBody["template"]["outputs"][0])

    return responseBodies

## "오늘 급식 별점"
@app.route('/todayschool/api/todaysmealrating', methods=['POST'])
def todaysmealrating():
    body = request.get_json()
    if not userdb.isExist(body['userRequest']['user']['id']):
        return template.unregistered()
    userInfo = userdb.select(body['userRequest']['user']['id'])
    mealsraw = neisapi.mealServiceDietInfo(userInfo[2], userInfo[3], currentDate())
    if str(type(mealsraw)) == "<class 'list'>":
        quickreplies = [{
                "label": "<취소>",
                "messageText": "취소",
                "action": "message",
                }]
        for mealraw in mealsraw:
            for menuraw in mealraw["menus"]:
                # 메뉴 이미 투표했는지 체크
                if not ratingdb.isExist(userInfo[1], menuraw.split(".")[0], currentDate()):
                    quickreply = {
                        "label": menuraw.split(".")[0], 
                        "messageText": menuraw.split(".")[0], 
                        "action": "block",
                        "blockId": "<ratemenu_block_id>"
                    }
                    quickreplies.append(quickreply)
        
        responseBody = template.mealrating(quickreplies)
    elif str(type(mealsraw)) == "<class 'str'>":
        responseBody = template.errormsg("오늘 급식은 없어요")
    else:
        responseBody = template.error()
    return responseBody

## "(메뉴명)", 오늘 급식 별점에서 넘어오는 블록의 스킬
@app.route('/todayschool/api/ratemenu', methods=['POST'])
def ratemenu():
    body = request.get_json()
    menu = body['userRequest']['utterance']
    responseBody = template.ratemenu(menu)
    return responseBody

## "(메뉴명)/★n"
@app.route('/todayschool/api/ratemenuend', methods=['POST'])
def ratemenuend():
    body = request.get_json()

    menu = body['action']['clientExtra']['menu']
    rate = body['action']['clientExtra']['rate']
    #메뉴의 별점을 DB에 반영하고
    ratingdb.insert((menu, rate, body['userRequest']['user']['id'], currentDate()))

    #----------------새로운 메뉴선택 시작-------------------
    responseBodies = todaysmealrating()
    responseBodies["template"]["outputs"].insert(0, template.ratemenuend(menu, rate)["template"]["outputs"][0])
    return responseBodies

#---------------------시간표--------------------------------
@app.route('/todayschool/api/todaystimetable', methods=['POST'])
def todaystimetable():
    body = request.get_json()
    if not userdb.isExist(body['userRequest']['user']['id']):
        return template.unregistered()
    userInfo = userdb.select(body['userRequest']['user']['id'])
    timetablesraw = neisapi.hisTimetable(userInfo[2], userInfo[3], currentDate(), userInfo[4], userInfo[5])
    if str(type(timetablesraw)) == "<class 'dict'>":

        title = timetablesraw['schname'] + " " +str(userInfo[4])+"학년 "+str(userInfo[5]) +"반 " +timetablesraw['date'][4:6] + "월 " + timetablesraw['date'][6:8] + "일 (" +Weekday(timetablesraw['date'])+")"
        tables = ""
        for timetableraw in timetablesraw['timetable']:
            table = str(timetableraw['period'])+"교시 : "+str(timetableraw['name'])+"\n"
            tables+=table
        tables += "학사일정 : "
        schedules = ""
        schedulesraw = neisapi.SchoolSchedule(userInfo[2], userInfo[3], currentDate())
        if str(type(schedulesraw)) == "<class 'list'>":
            for scheduleraw in schedulesraw:
                if scheduleraw[str(userInfo[4])] == 'Y':
                    schedules += (scheduleraw['name'] + ", ")
        if schedules == "":
            schedules+="없음"
        else:
            schedules = schedules[:-2]
        tables += schedules
        responseBody = template.timetable(title, tables)

    elif str(type(timetablesraw)) == "<class 'str'>":
        responseBody = template.errormsg("오늘은 시간표를 알 수 없어요")
    else:
        responseBody = template.error()
    return responseBody

#---------------------오늘 학교--------------------------------
@app.route('/todayschool/api/todayschool', methods=['POST'])
def todayschool():
    body = request.get_json()
    if not userdb.isExist(body['userRequest']['user']['id']):
        return template.unregistered()
    responseBody = todaysmeal()
    responseBody["template"]["outputs"].append(todaystimetable()["template"]["outputs"][0])
    return responseBody
#------------------------Server settings--------------------------------
def saveImageLink():
    while running:
        count1=0
        count2 = 0
        for user in userdb.returnAll():
            for i in range (0,5):
                mealsraw = neisapi.mealServiceDietInfo(user[2], user[3], currentDate(i))
                time.sleep(1)
                if str(type(mealsraw)) == "<class 'list'>":
                    for mealraw in mealsraw:
                        for menuraw in mealraw["menus"]:
                            menu = menuraw.split(".")[0]
                            if not imagedb.isExist(menu):
                                link = imglinker.getGoogleLink(menu)
                                imagedb.insert((menu, link))
                                count1 +=1
                            #URL 작동하는지 확인하고 없을시 새로 업뎃 count2
        print("[" + str(datetime.datetime.now()) + "] " + "Updated New Menu : "+str(count1)+", Old Menu : "+str(count2))
        time.sleep(1200)
#---------------------main--------------------------------
if __name__ == "__main__":
    print("[" + str(datetime.datetime.now()) + "] " + "Started New Instance")
    print("[" + str(datetime.datetime.now()) + "] " + "*-----* COMMAND LIST *-----*")
    print("[" + str(datetime.datetime.now()) + "] " + "Type 'tail -f nohup.out' to See Output (Live)")
    print("[" + str(datetime.datetime.now()) + "] " + "Type 'ps -ef | grep \"" + str(__file__) + "\"' to See Instances Info")
    print("[" + str(datetime.datetime.now()) + "] " + "Type 'kill " + str(os.getpid()) + "' to Stop This Instance")
    print("[" + str(datetime.datetime.now()) + "] " + "Type 'nohup python3 -u \"" + str(__file__) + "\" &' to Start New Instance")

    running=True
    #thread1 = threading.Thread(target=saveImageLink)
    #thread1.start()

    app.run(host='0.0.0.0', port=5000, threaded=True)

    running = False
    userdb.close()  
    imagedb.close()
    print("[" + str(datetime.datetime.now()) + "] " + "Stopped Instance")
    sys.exit()

    
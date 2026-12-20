import os
import requests
import json

class SchoolApi:

    base_params = {
        "KEY": os.environ.get("NEIS_API_KEY", ""),
        "Type": "json",
    }

    base_url = "https://open.neis.go.kr/hub/"

    allergiclist = ["empty", "난류", "우유", "메밀", "땅콩", "대두", "밀", "고등어", "게", "새우", "돼지고기", "복숭아", "토마토", "아황산염", "호두", "닭고기", "쇠고기", "오징어", "조개류"]

    def schoolInfo(self, name, schcode = 0): #학교 정보 (이름으로 검색 가능)
        URL = SchoolApi.base_url + "schoolInfo"
        params = {"SCHUL_NM": name}
        params.update(self.base_params)
        if schcode != 0:
            params.update({"SD_SCHUL_CODE": schcode})
        response = requests.get(URL, params)
        try:
            schools = json.loads(response.text)['schoolInfo'][1]['row']
            schooldatas = []
            for school in schools:
                schooldata = {
                    "name": school["SCHUL_NM"],
                    "location": school["ORG_RDNMA"].split()[0]+" "+school["ORG_RDNMA"].split()[1],
                    "link": school["HMPG_ADRES"],
                    "code1": school["ATPT_OFCDC_SC_CODE"],
                    "code2": school["SD_SCHUL_CODE"]
                }
                schooldatas.append(schooldata)
            return schooldatas

        except:
            try:
                code = json.loads(response.text)['RESULT']['CODE']
                if code == "INFO-200":
                    returnmsg = "해당 학교를 찾을 수 없습니다."
                else:
                    returnmsg = 0
                return returnmsg
            except:
                returnmsg = 0
                return returnmsg
    
    def classInfo(self, code1, code2, grade): #학급 정보
        URL = SchoolApi.base_url + "classInfo"
        params = {"ATPT_OFCDC_SC_CODE": code1, "SD_SCHUL_CODE": code2, "GRADE": grade}
        params.update(self.base_params)
        response = requests.get(URL, params)
        try:
            classes = json.loads(response.text)['classInfo'][1]['row']
            classlist = []
            for class_ in classes:
                classlist.append(class_["CLASS_NM"])
            return classlist

        except:
            try:
                code = json.loads(response.text)['RESULT']['CODE']
                if code == "INFO-200":
                    returnmsg = "해당 학년을 찾을 수 없습니다."
                else:
                    returnmsg = 0
                return returnmsg
            except:
                returnmsg = 0
                return returnmsg

    def mealServiceDietInfo(self, code1, code2, datefrom, dateto, typecode=0): #급식 정보
        URL = SchoolApi.base_url + "mealServiceDietInfo"
        params = {"ATPT_OFCDC_SC_CODE": code1, "SD_SCHUL_CODE": code2, "MLSV_FROM_YMD": datefrom, "MLSV_TO_YMD": dateto} #"MMEAL_SC_CODE": "2"
        params.update(self.base_params)
        if typecode != 0:
            params.update({"MMEAL_SC_CODE": typecode})
        response = requests.get(URL, params)
        try:
            meals = json.loads(response.text)['mealServiceDietInfo'][1]['row']
            mealdatas = []
            for meal in meals:

                menus = meal["DDISH_NM"].split("<br/>")
                newmenus = []
                for menu in menus:
                    split = menu.split()
                    newmenu = split[0] + "."
                    if len(split) > 1:
                        codelist = split[1].replace("(","").replace(")","").split(".")[:-1]
                        for code in codelist:
                            newmenu += (self.allergiclist[int(code)] + ".")
                    newmenus.append(newmenu)

                mealdata = {
                    "schname": meal["SCHUL_NM"],
                    "date": meal["MLSV_YMD"],
                    "name": meal["MMEAL_SC_NM"],
                    #"code": meal["MMEAL_SC_CODE"],
                    "menus": newmenus,
                    "cal": meal["CAL_INFO"]
                }
                mealdatas.append(mealdata)
            return mealdatas #str.split(".")[:-1] 사용

        except:
            try:
                code = json.loads(response.text)['RESULT']['CODE']
                if code == "INFO-200":
                    returnmsg = "해당 날짜의 급식을 찾을 수 없습니다."
                else:
                    returnmsg = 0
                return returnmsg
            except:
                returnmsg = 0
                return returnmsg

    def hisTimetable(self, code1, code2, date, grade, classn): #시간표 정보
        URL = SchoolApi.base_url + "hisTimetable"
        params = {"ATPT_OFCDC_SC_CODE": code1, "SD_SCHUL_CODE": code2, "ALL_TI_YMD": date, "GRADE": grade, "CLASS_NM": classn}
        params.update(self.base_params)
        response = requests.get(URL, params)
        try:
            timetablesraw = json.loads(response.text)['hisTimetable'][1]['row']
            timedata = {
                "schname": timetablesraw[0]["SCHUL_NM"],
                "date": timetablesraw[0]["ALL_TI_YMD"],
            }
            
            timetables=[]
            for timetableraw in timetablesraw:
                timetabledata = {
                    "period": timetableraw["PERIO"],
                    "name": timetableraw["ITRT_CNTNT"],
                }
                timetables.append(timetabledata)

            timedata['timetable']=timetables
            return timedata

        except:
            try:
                code = json.loads(response.text)['RESULT']['CODE']
                if code == "INFO-200":
                    returnmsg = "해당 날짜의 시간표를 찾을 수 없습니다."
                else:
                    returnmsg = 0
                return returnmsg
            except:
                returnmsg = 0
                return returnmsg

    def SchoolSchedule(self, code1, code2, date): #학사일정
        URL = SchoolApi.base_url + "SchoolSchedule"
        params = {"ATPT_OFCDC_SC_CODE": code1, "SD_SCHUL_CODE": code2, "AA_YMD": date}
        params.update(self.base_params)
        response = requests.get(URL, params)

        try:
            eventsraw = json.loads(response.text)['SchoolSchedule'][1]['row']
            eventdatas = []
            for eventraw in eventsraw:
                eventdata = {
                    "schname": eventraw["SCHUL_NM"],
                    "date": eventraw["AA_YMD"],
                    "name": eventraw["EVENT_NM"],
                    "1": eventraw["ONE_GRADE_EVENT_YN"],
                    "2": eventraw["TW_GRADE_EVENT_YN"],
                    "3": eventraw["THREE_GRADE_EVENT_YN"],
                }
                eventdatas.append(eventdata)
            return eventdatas

        except:
            try:
                code = json.loads(response.text)['RESULT']['CODE']
                if code == "INFO-200":
                    returnmsg = "해당 날짜의 학사일정을 찾을 수 없습니다."
                else:
                    returnmsg = 0
                return returnmsg
            except:
                returnmsg = 0
                return returnmsg
    



    

## EXAMPLE
'''
schoolapi = SchoolApi()
sch = schoolapi.schoolInfo("○○고")
print(schoolapi.classInfo(sch[0]["code1"], sch[0]["code2"], 1))
print(schoolapi.mealServiceDietInfo(sch[0]["code1"], sch[0]["code2"], 20221215))
print(schoolapi.hisTimetable(sch[0]["code1"], sch[0]["code2"], 20221215, 1, 1))
print(schoolapi.SchoolSchedule(sch[0]["code1"], sch[0]["code2"], 20221215))
'''

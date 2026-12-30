"""지어낸 예시 자기소개서와 답변. 직접 입력하지 않으면 이 내용으로 진행한다."""

SAMPLE = {
    "ko": {
        "job": "IT 개발",
        "letter": "저는 컴퓨터공학을 전공하며 교내 식당 메뉴 알림 앱을 만들었습니다. "
                  "처음에는 서버가 자주 멈췄지만, 로그를 분석해 중복 요청을 줄이고 캐시를 적용했습니다. "
                  "그 결과 응답 시간이 3초에서 0.5초로 줄었고 학생 400명이 사용했습니다. "
                  "또한 네 명이 참여한 팀 프로젝트에서 일정 관리를 맡아 매주 진행 상황을 공유했습니다.",
        "answer": "서버가 자주 멈춰서 먼저 로그를 확인했습니다. 같은 요청이 여러 번 들어오는 것을 발견하고 캐시를 적용했습니다. 그 뒤로는 훨씬 빨라졌습니다.",
    },
    "en": {
        "job": "Software development",
        "letter": "I study computer science and built an app that sends campus cafeteria menus to students. "
                  "At first the server crashed often, so I analyzed the logs, removed duplicate requests, and added a cache. "
                  "Response time fell from 3 seconds to 0.5 seconds, and 400 students used the app. "
                  "I also managed the schedule for a four-person team project and shared our progress every week.",
        "answer": "The server crashed often, so I checked the logs first. I found that the same request was coming in many times, and I added a cache. After that it was much faster.",
    },
    "vi": {
        "job": "Phát triển phần mềm",
        "letter": "Tôi học ngành khoa học máy tính và đã xây dựng ứng dụng thông báo thực đơn căng tin cho sinh viên. "
                  "Lúc đầu máy chủ thường xuyên bị treo, nên tôi đã phân tích nhật ký, loại bỏ các yêu cầu trùng lặp và thêm bộ nhớ đệm. "
                  "Thời gian phản hồi giảm từ 3 giây xuống 0,5 giây và có 400 sinh viên sử dụng ứng dụng. "
                  "Tôi cũng quản lý tiến độ cho một dự án nhóm bốn người và chia sẻ tình hình mỗi tuần.",
        "answer": "Máy chủ thường xuyên bị treo nên trước tiên tôi kiểm tra nhật ký. Tôi phát hiện cùng một yêu cầu được gửi nhiều lần và đã thêm bộ nhớ đệm. Sau đó ứng dụng nhanh hơn nhiều.",
    },
}

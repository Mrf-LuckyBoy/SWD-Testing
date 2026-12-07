## Question
![](/assets/q_data_format.png)
## Response Section
- JSON และ Protocal Buffer ทั้งคู่เป็น Format ของ data สำหรับเป็นตัวการในการสื่อสารกันของระบบ JSON จะเป็น format data ที่เป็น text base ส่วน Protocal Buffer เป็น binary based 

- JSON
    - ข้อดี
        - อ่านและทำความเข้าใจง่าย
        - เป็นที่นิยมสำหรับ REST API
        - Debug ผลลัพท์ได้ง่าย
    - ข้อเสีย
        - มีขนาดที่ใหญ่เพราะเป็น text base
- Protocal Buffer
    - ข้อดี
        - มีขนาดที่เล็ก เพราะเป็น binary based
        - มีการกำหนด Data Schema ที่ชัดเจน
    - ข้อเสีย
        - ไม่สามารถอ่านข้อมูลได้โดยตรง
        - Debug ได้ยากกว่า JSON

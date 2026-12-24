


# Homework: Cloud Node Architecture & Multi-Server Authentication

**ชื่อ-นามสกุล:** นาย พงศกร เพชรชูช่วย
**รหัสนักศึกษา:** 6714951019



## รายละเอียดโปรเจกต์ (System Overview)

ระบบ Cloud Node จำลองที่แบ่งการทำงานออกเป็น 3 เซิร์ฟเวอร์ (Node) แยกโปรเซสกันด้วย `multiprocessing`:
1. **Node 1 (Auth Server) รันที่พอร์ต 8000:** ทำหน้าที่แสดงหน้าเว็บฟอร์ม Login, รับข้อมูล POST และตรวจสอบ username/password หากถูกต้องจะไปดึงข้อมูลจาก Node 2 และส่ง Log ไปที่ Node 3
2. **Node 2 (Data Server) รันที่พอร์ต 8001:** ทำหน้าที่ให้บริการข้อมูลในรูปแบบ JSON เมื่อมีการร้องขอจาก Node 1
3. **Node 3 (Log Server) รันที่พอร์ต 8002:** ทำหน้าที่รับข้อความประวัติการเข้าสู่ระบบและบันทึกลงในไฟล์ `server_log.txt`



## ขั้นตอนการติดตั้งและการรันระบบ (How to Run)

1. โคลนคลังโค้ดนี้ลงเครื่อง:
```bash
git clone https://github.com/DrxgonLuvRobood/Server_Side_Development.git
cd homework_cloud_node
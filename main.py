from fastapi import FastAPI
import random
import uvicorn

app = FastAPI()

facts_list = [
    "1. U 24/7 Google qidiruv tizimida yashaydi.",
    "2. Brauzer ochilishi bilan barmoqlari avtomatik 'google.com' deb yozadi.",
    "3. U Google ichidan Googleni qidiradigan yagona inson.",
    "4. Uning tushiga ham Google algoritmlari kiradi.",
    "5. Agar internet o'chsa, u hayotni 'Offline' rejimida ham qidirib ko'radi.",
    "6. Uning fikricha, 'google.com' yozish — bu meditatsiya turi.",
    "7. Xudoyberdi Google bosh sahifasidagi har bir pikselni yoddan biladi.",
    "8. U hatto suv ichishdan oldin 'suv ichishning foydalari'ni Googledan so'raydi.",
    "9. Uning klaviaturasida 'G', 'O', 'L', 'E' tugmalari tezroq yeyiladi.",
    "10. U Google'dan biror nima so'ramasa, o'zini yolg'iz his qiladi.",
    "11. Uning qon guruhini tekshirishsa, ichidan 'Search Engine' chiqadi.",
    "12. U xolodilnikni ochganda ham ichidan qidiruv satrini kutadi.",
    "13. U Google Doodles'ning eng katta muxlisi.",
    "14. Do'stlari unga 'Xudoyberdi-pedia' deb nom berishgan.",
    "15. U 'I'm Feeling Lucky' tugmasini bosishga qo'rqmaydigan jasur inson.",
    "16. Uning miyasi 'Search Console' bilan sinxronlangan.",
    "17. U 24 soat davomida 'google.com' deb yozmasa, barmoqlari qichishadi.",
    "18. U hatto o'z ismini ham Googledan qidirib tekshiradi.",
    "19. Uning uchun dunyodagi eng go'zal manzara — Google logotipi.",
    "20. U Googleni ko'p ishlatganidan serverlar 'aka, dam oling' deb yozadi.",
    "21. Uning sevimli rangi — Google logotipidagi to'rt xil rang.",
    "22. U uxlaganda 'Search History'sini o'chirib yotadi.",
    "23. U uchun eng katta jazo — Google'siz qolish.",
    "24. U 'Ok Google' deyish o'rniga qo'lda 'google.com' deb yozadi.",
    "25. Uning kompyuteri 99% vaqtini bitta saytda o'tkazadi.",
    "26. U Google Maps'dan o'z xonasini qidirib topgan.",
    "27. Uning fikricha, dunyoni Google boshqaradi.",
    "28. U bir kunda 5000 marta 'Enter' tugmasini bosadi.",
    "29. Uning brauzeridagi 'Home' tugmasi — bu Google.",
    "30. U Google Translate orqali mushuklar bilan gaplashmoqchi bo'ladi.",
    "31. Uning har bir gapi 'Googledan ko'rdim' bilan boshlanadi.",
    "32. U ovqat pishirganda ham taymerni Googledan so'raydi.",
    "33. Uning uchun kitob o'qish — bu qog'ozli Google.",
    "34. U Google Earth'da yangi orollarni qidiradi.",
    "35. U bir vaqtning o'zida 100 ta Google sahifasini ocha oladi.",
    "36. Uning eng yaqin do'sti — qidiruv algoritmi.",
    "37. U har doim 'Incognito' rejimida ham Googledan foydalanadi.",
    "38. Uning uchun hayot — bu bitta katta qidiruv so'rovi.",
    "39. U tushlikka nima yeyishni ham Googledan so'raydi.",
    "40. Uning klaviaturasida 'Space' o'rniga 'Google' deb yozilgan.",
    "41. U Google serverlarini qizitib yuboradigan asosiy odam.",
    "42. U har doim 'Searching...' holatida yuradi.",
    "43. Uning ko'zlari faqat Google uchun moslashgan.",
    "44. U biror narsani Googledan topolmasa, u narsa yo'q deb hisoblaydi.",
    "45. U Google Images'dan o'zining 3D rasmini qidiradi.",
    "46. U Google Assistant bilan soatlab bahslashadi.",
    "47. Uning WiFi paroli ham Google bilan bog'liq.",
    "48. U har kuni yangi qidiruv komandalarini o'rganadi.",
    "49. Uning maqsadi — barcha qidiruv natijalarini o'qib chiqish.",
    "50. U ushbu faktlarni ham baribir Googledan tekshiradi."
]

@app.get("/")
async def home():
    # Faqat bitta tasodifiy gapni qaytaradi
    return random.choice(facts_list)

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
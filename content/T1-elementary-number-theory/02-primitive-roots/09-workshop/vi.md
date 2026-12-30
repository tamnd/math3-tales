---
title: Sân sau bữa tiệc
form: 2
quote: "Trước bữa tiệc tôi là một cuộn. Bây giờ tôi là một bài học."
by: "Cuộn chỉ"
---

Khách đã về, nồi súp đã cạn, các vũ công gác chân lên cao mà ngủ. Chưa ai dọn sân. Phấn còn nằm đó, cùng một bộ bài, một cuộn chỉ, hai chiếc khay và một chồng đĩa giấy cao ngất mà bà bếp mua về rồi chẳng ai dùng đến. Các mặt số vẫn còn vẽ trên nền gạch. Ai bước qua cổng cũng được thử mọi thứ, không cần biết nhảy.

## Phòng thí nghiệm

### 1. Vũ công số 2 đi được bao xa?

Vũ công số 2 bắt đầu ở phiến 1, mỗi nhịp nhân đôi, bỏ đi những vòng trọn vẹn, và dừng lại khi trở về phiến 1. Dưới đây là năm mặt số, có 13, 17, 19, 23 và 31 phiến. Cả năm số đều là số nguyên tố, nên mọi phiến trừ phiến 0 đều gỡ lại được, và phiến nào cũng có thể được ghé thăm. Anh có ghé hết không?

::: {.play #dancer-two}
![](figs/01-vi.svg)

**Vũ công số 2 ghé bao nhiêu phiến?** Chọn một mặt số, nói ra điều bạn đoán, rồi cho anh ấy nhảy.

Nếu làm trên giấy thì như sau. Viết số 1 rồi nhân đôi. Khi kết quả bằng hoặc lớn hơn số phiến thì trừ đi số phiến một lần. Tiếp tục cho đến khi số 1 trở lại, và đếm số bước. Trước khi làm, hãy đoán xem anh sẽ ghé mọi phiến trừ phiến 0, đúng một nửa, hay còn ít hơn nữa.
:::

Đây là kết quả. Bạn hãy đoán xong rồi mới đọc.

| Số phiến | 13 | 17 | 19 | 23 | 31 |
|---|---:|---:|---:|---:|---:|
| Số phiến trừ phiến 0 | 12 | 16 | 18 | 22 | 30 |
| Số bước của vũ công số 2 | 12 | 8 | 18 | 11 | **5** |
| Ngắn hơn mấy lần | 1 | 2 | 1 | 2 | 6 |

Mặt số lớn nhất lại có đường đi ngắn nhất. Trên 31 phiến, anh đi 1, 2, 4, 8, 16, mà hai lần 16 là 32, tức là đã về 1. Mặt số lớn hay nhỏ không cho ta biết đường đi dài bao nhiêu. Nó chỉ cho biết những độ dài nào có thể xảy ra, vì số bước luôn là ước của con số ở dòng thứ hai. Trên 13 và 19 phiến, 2 là căn nguyên thủy, còn trên ba mặt số kia thì không.

### 2. Chia bài cho đến khi về nhà

Lấy tám lá bài, xếp thành một hàng theo thứ tự: át, 2, 3, cho đến 8. Rồi chia như sau. Bốn lá đầu đặt vào khay trái, bốn lá cuối vào khay phải, giữ nguyên thứ tự. Sau đó xếp một hàng mới, một lá từ khay trái, một lá từ khay phải, lại một lá từ khay trái, cho đến khi hai khay hết bài. Hàng bây giờ là A, 5, 2, 6, 3, 7, 4, 8. Làm lại như thế với hàng mới, rồi thêm một lần nữa. Sau lần thứ ba, các lá bài trở về đúng thứ tự ban đầu.

![Hình 1. Tám lá bài qua ba lần chia. Lá át và lá 8 không hề nhúc nhích, còn các lá khác về nhà cùng một lúc.](figs/02-vi.svg)

Cả bộ bài 52 lá thì cần chia mấy lần? Số lá nhiều gấp hơn sáu lần đấy. Hãy nói ra một con số rồi hãy đọc tiếp.

| Số lá bài | 8 | 10 | 16 | 52 | 54 | 64 |
|---|---:|---:|---:|---:|---:|---:|
| Số lần chia để về nhà | 3 | 6 | 4 | **8** | **52** | 6 |

Tám lần là xong. Nhưng nếu ai đó để quên hai lá phăng teo trong bộ bài thì phải chia 52 lần.

Để thấy lý do, ta đếm các chỗ từ 0, vậy lá át nằm ở chỗ 0. Một lá thuộc nửa đầu, nằm ở chỗ $k$, sẽ có $k$ lá cùng khay xếp trước mình, và cũng ngần ấy lá của khay kia. Thế là nó đến chỗ $2k$. Trong bộ 52 lá, nửa sau bắt đầu từ chỗ 26. Lá ở chỗ 26 đến chỗ 1, lá ở chỗ 27 đến chỗ 3, và nói chung lá ở chỗ $k$ đến chỗ $2k-51$. Nhưng như thế chính là nhân đôi rồi bỏ đi 51. Các lá bài là vũ công số 2 trên mặt số 51 phiến, mỗi lá xuất phát từ một phiến khác nhau. Lá ở chỗ 1 về nhà khi $2^s$ là 1 trên mặt số ấy, và lúc đó các lá khác cũng về nhà, vì chỗ của lá nào cũng được nhân với cùng số $2^s$. (Lá đầu và lá cuối thì chẳng rời chỗ lần nào.) Ta có $2^8=256=5\cdot51+1$, và không lũy thừa nào nhỏ hơn làm được việc đó. Với 54 lá, mặt số có 53 phiến, và trên đó vũ công số 2 ghé đủ cả 52 phiến.

### 3. Sợi chỉ trên đĩa giấy

Cắt mười hai khía trên vành một chiếc đĩa giấy, cách đều như các giờ trên đồng hồ, và đánh số từ 0 đến 11. Gài đầu sợi chỉ vào khía 0. Rồi chọn một bước, chẳng hạn 5, và mỗi lần kéo chỉ đi thêm năm khía: 5, 10, 3, 8, tiếp tục như thế cho đến khi về lại 0. Với bước 5, chỉ một sợi là mắc đủ mười hai khía, và một ngôi sao hiện ra. Với bước 3, sợi chỉ về lại sau bốn khía, và muốn mắc tám khía còn lại phải cần thêm hai sợi nữa. Với những bước nào thì một sợi là đủ?

![Hình 2. Cùng một chiếc đĩa với các bước 5, 3 và 8. Sợi chỉ bắt đầu ở khía màu cam.](figs/03-vi.svg)

| Bước | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Số khía trên một sợi | 12 | 6 | 4 | 3 | 12 | 2 |
| Số sợi để mắc đủ các khía | 1 | 2 | 3 | 4 | 1 | 6 |

Các bước từ 7 đến 11 cho những hình giống như các bước từ 5 xuống 1, chỉ là quấn theo chiều ngược lại. Số sợi cần dùng là ước chung lớn nhất của bước và 12, nên một sợi là đủ với các bước 1, 5, 7 và 11.

Bây giờ lấy bút chì, ghi cạnh các khía từ 0 đến 11 đường đi của vũ công số 2 trên mặt số 13: 1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7. Lần theo sợi chỉ bước 3 một lần nữa và đọc các số bút chì: 1, 8, 12, 5. Đó là đường đi của vũ công số 8, người được ghi cạnh khía 3. Sợi chỉ bước 5 là đường đi của vũ công số 6, người ghé thăm tất cả. Chiếc đĩa giấy chẳng biết phép nhân là gì, thế mà vẫn vẽ được đường đi của từng vũ công trên mười ba phiến đá.

## Câu đố

Mấy câu đầu thì dễ. Đến ba câu cuối nên có sẵn một chiếc ghế và một cái bánh quy.

1. Trên 17 phiến, vũ công số 2 về đến nhà sau 8 bước. Sau 100 nhịp anh đứng ở phiến nào?
2. Trên mặt số $n$ phiến, với $n$ từ 3 trở lên, vũ công số $n-1$ bắt đầu nhảy. Người ấy cần mấy bước?
3. Lấy 14 lá bài và chia như ở thí nghiệm thứ hai. Phải chia mấy lần thì bài về nhà? Chia được nửa chừng, hàng bài trông thế nào?
4. Trên 13 phiến, vũ công số 4 và vũ công số 10 mỗi người cần sáu bước. Vũ công mang số là tích của hai người ấy cần mấy bước? Còn tích của vũ công số 9 và vũ công số 12, một người cần ba bước, một người cần hai bước, thì sao?
5. Dùng bảng nhịp từ 0 đến 11 với các phiến 1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7. Những phiến $x$ nào có $x^2\equiv10\pmod{13}$? Với những nhịp $x$ nào từ 0 đến 11 thì $5^x\equiv8\pmod{13}$?
6. Một mặt số có 23 phiến. Hãy chứng tỏ vũ công số 5 ghé mọi phiến trừ phiến 0, mà chỉ nhìn đúng hai nhịp.
7. Chu kỳ của $\tfrac1{49}$ và của $\tfrac1{77}$ dài bao nhiêu?
8. Trên mặt số 24 phiến, vũ công nào về nhà được thì chậm nhất hai bước là về. Vì sao? Với 48 phiến có còn đúng không?
9. Nhân tất cả các căn nguyên thủy modulo 13 với nhau. Kết quả là gì? Hãy chứng tỏ rằng với mọi số nguyên tố lớn hơn 3, kết quả vẫn thế.

::: {.answers}
**Lời giải.**

1. $100=12\cdot8+4$, nên anh đứng ở chỗ của nhịp 4: phiến 16.
2. Hai bước. Phiến của người ấy nằm ngay trước phiến 0, nên $n-1$ là $-1$, và $(-1)\cdot(-1)=1$. Một bước thì chưa đủ, vì $n-1$ không phải là 1.
3. Mặt số có 13 phiến, nên cần 12 lần chia. Sau sáu lần, $2^6=64$ là 12, tức là $-1$, và lá ở chỗ $k$ nằm sang chỗ $13-k$. Mười hai lá ở giữa nằm theo thứ tự ngược lại, còn lá đầu và lá cuối vẫn ở chỗ cũ.
4. $4\cdot10=40$ là 1, và vũ công số 1 cần một bước. $9\cdot12=108$ là 4, và vũ công số 4 cần sáu bước. Quy tắc "nhân hai số bước với nhau" chỉ chắc chắn đúng khi hai số bước nguyên tố cùng nhau.
5. Phiến 10 ở nhịp 10. Hai lần nhịp của $x$ phải là 10 hoặc $10+12=22$, nên nhịp ấy là 5 hoặc 11, ứng với phiến 6 và phiến 7. Ở câu sau, 5 ở nhịp 9 và 8 ở nhịp 3. Khi chia cho 12, $9x$ phải dư 3, và điều đó xảy ra với $x=3$, $7$ và $11$.
6. Số bước là ước của 22, nên chỉ có thể là 1, 2, 11 hoặc 22. Sau 2 bước anh ở phiến $25-23=2$. Sau 4 bước ở phiến 4, sau 8 bước ở phiến 16, và $11=8+2+1$, nên sau 11 bước anh ở $16\cdot2\cdot5=160=6\cdot23+22$. Ở nhịp 2 và nhịp 11 anh đều chưa về nhà, vậy anh cần 22 bước.
7. Với 7, vũ công số 10 cần sáu bước, nên với 49 anh cần một bội của 6 mà là ước của $\varphi(49)=42$, tức là 6 hoặc 42. Nhưng $10^6=20408\cdot49+8$, nên đáp số là 42. Với 77, anh đặt một chân trên 7, một chân trên 11, cần sáu và hai bước, nên đáp số là 6.
8. Ai về nhà được thì số của người ấy không chia hết cho 2, cũng không chia hết cho 3. Một chân đặt trên mặt số 3, ở đó các phần tử khả nghịch là 1 và $-1$. Chân kia đặt trên mặt số 8, ở đó 1, 3, 5 và 7 bình phương lên đều là 1. Vì thế sau hai bước cả hai chân đã ở nhà. Với 48 phiến thì không còn đúng: $5^2=25$ không phải là 1.
9. $2\cdot6\cdot7\cdot11=924=71\cdot13+1$, nên kết quả là 1. Nếu $g$ là căn nguyên thủy thì phiến gỡ được $g$ cũng là căn nguyên thủy, vì nó đi đúng con đường ấy theo chiều ngược lại. Hai phiến này khác nhau, vì nếu không thì $g^2=1$, mà với $p-1>2$ phần tử khả nghịch thì về nhà như vậy là quá sớm. Vậy các căn nguyên thủy đứng thành từng cặp, và mỗi cặp cho 1.
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải cẩn thận |
|---|---|---|
| Khi nào vũ công về đến nhà? | Sau $\operatorname{ord}_n(a)$ bước, và số này là ước của $\varphi(n)$ | Chỉ khi $a$ nguyên tố cùng nhau với $n$ |
| Bao nhiêu người cần đúng $d$ bước? | $\varphi(d)$ người, với mỗi ước $d$ của $p-1$ | Khi $p$ là số nguyên tố. Trên 8 phiến thì sai |
| Có ai ghé thăm tất cả không? | Mặt số nguyên tố nào cũng có, đó là căn nguyên thủy | Chứng minh không nói đó là ai |
| Thử $g$ bằng cách nào? | $g^{(p-1)/q}$ khác 1 với mọi ước nguyên tố $q$ của $p-1$ | Phải phân tích được $p-1$ ra thừa số |
| Mặt số nào có người như vậy? | $2$, $4$, $p^k$ và $2p^k$, với $p$ lẻ | Từ 8 trở lên, ngọn tháp số hai không có ai |
| Đổi nhân thành cộng bằng cách nào? | Dùng chỉ số, modulo $p-1$ | Bảng thay đổi theo $g$, và khi $p$ lớn thì chỉ số rất khó tìm |
| Khi nào mọi người cùng ở nhà? | Khi chuông reo, ở nhịp $\lambda_C(n)$ | Chuông có thể reo sớm hơn nhịp $\varphi(n)$ rất nhiều |
| Chu kỳ dài bao nhiêu? | $\operatorname{ord}_n(10)$ | Chỉ khi mẫu số không chia hết cho 2 và cho 5 |
| Tất cả những thứ ấy là gì? | Một nhóm cyclic, một chiếc đồng hồ | Các phần tử khả nghịch cũng có thể là nhiều đồng hồ |

::: {.verse}
**Sân sau bữa tiệc**

| Bài chia tám lượt về nhà,
| Chỉ đi ba khía, hoặc là bốn thôi.
| Người nhân đôi mãi, nhân đôi,
| Đến khi gặp một thì ngồi nghỉ chân.
|
| Mặt sân chẳng nói xa gần,
| Chẳng khai ai phải mấy lần mới xong.
| Chỉ rằng: đã đứng trong vòng,
| Bước đi gỡ được, cuối cùng về thôi.
:::

## Cánh cửa tiếp theo

Sáng sớm, Oliver cầm chiếc muôi múc súp đi khắp mười ba phiến đá và gõ lên từng phiến. Cậu chẳng định làm gì cả. Nhưng có phiến kêu trong, như thể bên dưới có hầm rỗng, có phiến kêu đục. Những phiến kêu trong là 1, 3, 4, 9, 10 và 12.

Alice nhìn sáu con số ấy một lúc. Rồi cô lấy mẩu phấn còn lại, nhân mỗi phiến với chính nó.

![Hình 3. Những phiến kêu trong có màu xanh. Bên phải, mỗi phiến được nhân với chính nó trên mặt số mười ba.](figs/04-vi.svg)

Các tích là 1, 4, 9, 3, 12, 10, rồi lại chính những số ấy theo chiều ngược lại: 10, 12, 3, 9, 4, 1. Những phiến kêu trong là các số chính phương trên mặt số. Phiến nào trong số đó cũng xuất hiện hai lần, còn sáu phiến kia không xuất hiện lần nào. Có bảng nhịp của vũ công số 2 thì đã thấy được từ trước, vì các số chính phương nằm ở những nhịp chẵn: đi $i$ bước hai lần là đi $2i$ bước.

"Còn ở sân lớn nhất thì sao?" Oliver hỏi. Sân ấy có 101 phiến, và cậu nhìn chiếc muôi trong tay, nó đã cong rồi. Những số nào trên mặt số là số chính phương, và có thể nghe ra điều đó mà không phải thử hết tất cả không?

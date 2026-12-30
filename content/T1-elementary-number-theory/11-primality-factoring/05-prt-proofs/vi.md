---
title: Lá thư ai cũng kiểm được
form: 2
quote: "Xưởng đã nhận được lời hứa danh dự của cậu. Chúng tôi đã cân và xếp nó lên kệ, cạnh những lời hứa khác."
by: "Xưởng khóa, thư trả lời Oliver"
---

Bưu kiện từ xưởng khóa quay về cùng chuyến thư buổi sáng. Bên trong, $577$ vẫn nằm yên trong ổ rơm, không sứt mẻ gì, huy hiệu còn nguyên. Trên nắp hộp có ai đó viết hai chữ bằng bút chì đỏ: "Gần chắc?"

Oliver coi đó là chuyện của mình. Chính mắt cậu thấy $577$ trả lời đủ mười câu hỏi. Cậu bèn ngồi xuống bậc thềm, lấy tờ giấy đẹp nhất, viết rằng cậu lấy danh dự ra bảo đảm $577$ là số nguyên tố, rồi ký hai lần. Trước bữa tối đã có thư trả lời. Thư viết rất lịch sự, và xin một thứ mà người không quen Oliver cũng kiểm được.

Với hợp số thì dễ. Cứ viết $561=33\cdot17$, ai cũng nhân lại được. Nhưng làm sao viết ra giấy rằng một số **không** tách được?

![Hình 1. Thứ mà xưởng khóa gửi trả: số 577 còn nguyên huy hiệu, và hai chữ trên nắp hộp.](figs/01-vi.svg)

## Một chuyến đi không bỏ sót ai

Giáo sư Abel dọn một chiếc bàn tròn $7$ chỗ. Ông đặt một cái cốc vào chỗ số $1$ và bảo mỗi bước là nhân với $3$. Cái cốc sang $3$, rồi sang $9$ tức là $2$, rồi $6$, $4$, $5$, và đến bước thứ sáu thì về lại $1$. Nó đã ghé mọi chỗ, trừ chỗ số $0$.

Rồi ông lấy chiếc bàn $9$ chỗ. Alice thử hết các bước nhân có thể đưa cốc về $1$, không bước nào đi được trọn vòng. Khá nhất, như bước "nhân $2$", cũng chỉ ghé được sáu trong tám chỗ. Chỗ $3$ và chỗ $6$ lần nào cũng bị bỏ sót.

| Bàn | Bước | Chuyến đi | Đã ghé, không kể số 0 |
|---:|---|---|---:|
| 7 | nhân 3 | 3, 2, 6, 4, 5, 1 | 6 trên 6 |
| 7 | nhân 2 | 2, 4, 1 | 3 trên 6 |
| 9 | nhân 2 | 2, 4, 8, 7, 5, 1 | 6 trên 8 |
| 9 | nhân 4 | 4, 7, 1 | 3 trên 8 |

![Hình 2. Ở bàn 7 chỗ, "nhân 3" ghé mọi chỗ trừ chỗ số 0. Ở bàn 9 chỗ, "nhân 2" bỏ sót 3 và 6.](figs/02-vi.svg)

Do xui, hay chỗ $3$ của bàn $9$ chỗ có vấn đề? Cứ đặt cốc vào đó xem. Nhân $2$ được $6$. Nhân $2$ nữa được $12$, tức là $3$. Nhân $5$, nhân $7$, nhân gì tùy bạn. Lúc nào cốc cũng đứng ở $0$, $3$ hoặc $6$. Đó là các bội của $3$. Đem một bội của $3$ nhân lên thì vẫn là bội của $3$, mà bớt đi $9$ thì cũng vẫn thế, vì chính $9$ là bội của $3$.

![Hình 3. Ở bàn 9 chỗ có lối vào căn phòng của các bội của 3, nhưng không có lối ra.](figs/03-vi.svg)

Đó là một căn phòng có cánh cửa chỉ mở vào trong. Chuyến đi nào đã bước vào đấy thì không bao giờ về tới $1$ nữa.

Giờ ta lật ngược lại. Lấy một số $n$ bất kỳ, và giả sử có người chỉ cho ta xem một chuyến đi trên bàn $n$ chỗ, ghé đủ mọi chỗ trừ chỗ số $0$ rồi kết thúc ở $1$. Liệu $n$ có thể có một ước $d$ khác $1$ và khác $n$ không? Nếu có, $d$ là một trong các chỗ ngồi. Chuyến đi phải ghé qua đó. Từ lúc ấy nó bị nhốt cùng các bội của $d$ và không thể kết thúc ở $1$. Thế mà nó đã kết thúc ở $1$. Vậy không có số $d$ nào như thế, và $n$ là số nguyên tố.

Ở đây không còn chữ "gần" nào. Một chuyến đi trọn vòng là một **chứng minh** rằng $n$ là số nguyên tố.

## Ba phép tính thay cho 576 bước

Với $577$, chuyến đi trọn vòng dài $576$ bước. Ở xưởng chẳng ai chịu ngồi đếm, còn với một số $300$ chữ số thì có muốn đếm cũng không nổi. Nhưng ta không cần cả danh sách. Ta chỉ cần biết chuyến đi không về $1$ quá sớm.

Giả sử nó về $1$ lần đầu sau $k$ bước. Từ $1$, đúng vòng ấy lại bắt đầu, nên nó đứng ở $1$ sau $k$, $2k$, $3k$ bước, còn ở quãng giữa thì không bao giờ. Nếu sau $576$ bước nó cũng đứng ở $1$ thì $576$ bước vừa khít một số nguyên lần vòng ấy.

Giả sử có nhiều hơn một vòng. Ta có $576=2\cdot2\cdot2\cdot2\cdot2\cdot2\cdot3\cdot3$, nên số vòng chia hết cho $2$ hoặc cho $3$. Nếu chia hết cho $2$ thì ở nửa đường, sau $288$ bước, cốc đứng ở $1$. Nếu chia hết cho $3$ thì ở một phần ba đường, sau $192$ bước, cốc đứng ở $1$. Vậy chỉ cần nhìn vào hai lúc ấy thôi!

![Hình 4. Ba chuyến đi trên bàn 577 chỗ, mỗi chấm là một lần về 1. Chuyến nào về quá sớm thì sẽ đứng ở 1 lúc nửa đường hoặc lúc một phần ba đường.](figs/04-vi.svg)

Oliver được chọn bước nhân, và cậu chọn $2$. Lúc nửa đường, cốc đứng ở $1$. Cậu đặt bút chì xuống, tuyên bố rằng thế thì $577$ là hợp số, và cậu xin rút lại danh dự. Nhưng một chuyến đi quá ngắn không nói xấu gì được con số. Ở bàn $7$ chỗ, bước "nhân $2$" cũng quá ngắn, vậy mà $7$ vẫn là số nguyên tố. Ta phải tìm bước khác. Với $3$ cũng không xong. Với $5$ thì được.

| Hỏi bước "nhân 5" | Tính modulo $577$ | Được không? |
|---|---|---|
| Cuối đường có ở $1$ không? | $5^{576}\equiv1$ | được |
| Nửa đường có khác $1$ không? | $5^{288}\equiv576$ | được |
| Một phần ba đường có khác $1$ không? | $5^{192}\equiv363$ | được |

Vậy phải sau $576$ bước chuyến đi mới về $1$ lần đầu. Trước đó nó không đứng hai lần ở cùng một chỗ, vì bước nào cũng đi lùi lại được, và cứ lùi thì sẽ gặp một lần về $1$ sớm hơn. Nó cũng không bao giờ đứng ở số $0$, vì từ đó chẳng ai về được. Thế là có $576$ chỗ khác nhau, mà ngoài số $0$ ra thì chỉ có chừng ấy chỗ. Nó đã ghé hết.

Bây giờ viết thư được rồi, và chỉ cần một tấm bưu thiếp: "$577$. Hãy lấy $5$. $576$ chỉ gồm các thừa số $2$ và $3$." Ai nhận được thì tính ba lũy thừa, trong bảng giá của bác gác cửa đó là một món nhỏ. Người ấy không phải tin ai cả. Tờ giấy như vậy gọi là một **chứng chỉ** nguyên tố. Ngoài đời, chứng chỉ có giá trị là nhờ con dấu của nơi cấp. Tờ này không có dấu, và cũng không cần.

::: {.verse}
**Tấm bưu thiếp**

| Không son, không dấu, không tên,
|     Không nhờ ông cậu bề trên nói vào.
| Chỉ ghi: "Cốc bước thế nào,
|     Đường dài mấy bước, mời vào đếm chơi."
| Ai ngờ cứ việc tính thôi,
|     Còn người viết có nuốt lời cũng xong.
:::

## Những lá thư trong phong bì

Xưởng khóa hài lòng, nhưng họ kỹ tính. Họ hỏi ai nói rằng $2$ và $3$ là số nguyên tố. Với $2$ và $3$ thì đấy là câu đùa. Với số lớn thì đấy là câu hỏi hay. Vì nếu có người gọi một thừa số là "nguyên tố" mà nó không phải thế, ta sẽ nhìn nhầm lúc. Vậy mỗi thừa số cần một lá thư riêng, và các thừa số trong lá thư ấy lại cần thư của chúng.

![Hình 5. Gia đình của lá thư cho 10 007. Dưới mỗi số nguyên tố là các thừa số nguyên tố của số đứng ngay trước nó.](figs/05-vi.svg)

Chuyện này có bao giờ hết không? Có, mà còn sớm nữa. Với số nguyên tố $n$ từ $5$ trở lên, $n-1$ là số chẵn, nên thừa số nguyên tố nào của nó cũng không quá một nửa $n$. Sau vài đời, nhà nào cũng về tới số $2$. Vì vậy, số nguyên tố nào cũng có một lá thư ngắn so với chính nó. Còn việc số nguyên tố nào cũng có ít nhất một bước nhân đi trọn vòng thì ở đây ta tạm tin.

Có một chỗ kẹt, nhưng kẹt lúc viết chứ không kẹt lúc đọc. Người viết phải biết các thừa số của $n-1$. Gặp một số nguyên tố $300$ chữ số tìm được do tình cờ thì có thể chẳng ai biết các thừa số ấy. Trường hợp đó có những loại thư khác, với những chuyến đi khác. Xưởng khóa thì có cách đơn giản. Họ đọc cây gia đình từ dưới lên và tự làm lấy số nguyên tố:

$$2\cdot41\cdot61+1=5003\qquad 2\cdot5003+1=10\,007$$

Họ nhân những số nguyên tố đã có thư với nhau, cộng thêm $1$, rồi nhờ bác gác cửa hỏi. Phần nhiều sẽ ra hợp số, khi ấy họ đổi thừa số khác. Nếu số mới vượt qua, các thừa số của $n-1$ đã có sẵn từ ngày nó ra đời.

## Những số có lá thư riêng

Với một số con số, $n+1$ dễ hơn $n-1$. Các số $2^p-1$ là như thế, chẳng hạn $2^7-1=127$. Chúng có một quy tắc rất ngắn. Bắt đầu từ $4$. Bình phương, bớt $2$, lấy số dư modulo $127$. Làm $p-2$ lần, ở đây là năm lần.

| Lần | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Số dư modulo $127$ | 4 | 14 | 67 | 42 | 111 | **0** |

Cuối cùng ra số $0$ thì đó là số nguyên tố, không ra số $0$ thì là hợp số. Đây là **phép kiểm tra Lucas-Lehmer**. Đằng sau nó cũng là một chuyến đi, nhưng trên một chiếc bàn lớn hơn, và ta tạm tin. Số $2047=2^{11}-1$ nghe nói vậy bèn ra cửa sổ lần nữa. Sau chín lần, nó đứng ở $1736$. Nó bảo thế cũng gần bằng $0$ rồi.

Nhờ quy tắc này, người ta đi săn những số nguyên tố lớn nhất. Đến cuối năm 2026, số lớn nhất mà ta đọc được là $2^{136279841}-1$, tìm ra tháng 10 năm 2024. Nó dài $41\,024\,320$ chữ số, còn lá thư của nó thì một dòng là xong.

Từ năm 2002, người ta còn biết một phép kiểm tra không cần đồng xu, cũng không cần thư, dùng được cho mọi số, và lượng công việc chỉ tăng vừa phải theo số chữ số. Trên thực tế nó chậm hơn nhiều so với bác gác cửa và đồng xu. Thế nên bác vẫn giữ đồng xu.

## Con đường đã đi

![Hình 6. Từ hai chữ "gần chắc" đến lá thư không cần ai tin.](figs/06-vi.svg)

::: {.verse}
**Trọn một vòng**

| Cốc đi khắp lượt quanh bàn,
|     Ghế nào cũng ghé, chẳng màng gần xa.
| Đi rồi lại trở về nhà,
|     Thế là chắc chắn, khỏi ta với mình.
| Ví bằng có ước ẩn hình,
|     Cốc vào chỗ ấy một mình khó ra.
:::

Sáng hôm sau, xưởng khóa gửi tới một tấm thiếp. Trên đó ghi "Nguyên tố", không có dấu hỏi, và bên dưới: "Xin gửi thêm một số nữa. Mỗi ổ khóa cần hai số." Chiều tối, Alice ngồi trước cánh cửa, tay cầm tấm bưu thiếp. Số nguyên tố thì nay đã có lá thư ai cũng kiểm được. Với cánh cửa thì cần một lá thư ngắn hơn nhiều, trên đó chỉ có một con số, là phần nhỏ hơn trong hai phần. Ai cũng kiểm được bằng một phép chia. Có điều, ai sẽ viết lá thư ấy đây?

## Bí mật toán học

> **Phép kiểm tra Lucas:** cho $n\ge2$. Nếu có một số $a$ sao cho $a^{n-1}\equiv1\pmod n$ và $a^{(n-1)/q}\not\equiv1\pmod n$ với mọi ước nguyên tố $q$ của $n-1$ thì $n$ là số nguyên tố.
>
> **Chứng chỉ:** số $a$ cùng các ước nguyên tố $q$ của $n-1$, và một chứng chỉ cho mỗi số $q$ ấy. Số nguyên tố nào cũng có chứng chỉ.
>
> **Phép kiểm tra Lucas-Lehmer:** cho $p$ là số nguyên tố lẻ, $M=2^p-1$, $s_0=4$ và $s_{k+1}=s_k^2-2$. Khi đó $M$ là số nguyên tố khi và chỉ khi $M$ chia hết $s_{p-2}$.

Cách đọc các ký hiệu: $a$ là bước nhân của chuyến đi, $a^k$ là chỗ đứng sau $k$ bước. Số bước cho tới lần đầu về $1$ gọi là **cấp** của $a$ modulo $n$. $(n-1)/2$ là nửa đường, $(n-1)/3$ là một phần ba đường. $s_k$ là con số có được sau $k$ lần làm theo quy tắc "bình phương rồi bớt $2$".

Vì sao quy tắc thứ nhất đúng? Cấp của $a$ là ước của $n-1$. Nếu nó nhỏ hơn $n-1$ thì nó cũng là ước của một trong các số $(n-1)/q$, và ở đó ta sẽ gặp $1$. Vậy cấp bằng $n-1$, chuyến đi ghé đủ $n-1$ chỗ trừ chỗ số $0$, và một ước $d$ với $1<d<n$ hẳn đã nhốt nó lại. Còn quy tắc của Lucas và Lehmer, cũng như việc số nguyên tố nào cũng có chứng chỉ, thì ta dùng mà không chứng minh.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chuyến đi trọn vòng | Cái cốc ghé mọi chỗ trừ chỗ số $0$ | Chứng minh một số là số nguyên tố |
| Bội của một ước | Căn phòng có cửa chỉ mở vào trong | Hiểu vì sao hợp số không có chuyến đi trọn vòng |
| Nửa đường và một phần ba đường | Chỉ nhìn đồng hồ vào hai lúc | Thay $576$ bước bằng ba lũy thừa |
| Chứng chỉ | Tấm bưu thiếp không đóng dấu | Thuyết phục một người không quen biết mình |
| Phép kiểm tra Lucas-Lehmer | Bình phương, bớt $2$, mong ra số $0$ | Kiểm tra những số như $2^p-1$ |

## Thử nghĩ xem

1. Hãy viết lá thư cho $97$ với bước nhân $5$. Ta có $96=2\cdot2\cdot2\cdot2\cdot2\cdot3$, $5^{48}\equiv96$ và $5^{32}\equiv35\pmod{97}$. Còn phải kiểm thêm điều gì?
2. Vì sao với $97$, bước nhân $3$ không dùng được, biết $3^{48}\equiv1$? Điều đó cho ta biết gì về $97$?
3. Nếu có người viết trong thư rằng $n-1$ gồm hai thừa số $2$ và $15$, mà không ai để ý rằng $15$ không phải số nguyên tố, thì hỏng ở chỗ nào?

::: {.answers}
**Lời giải.** 1. "$97$. Hãy lấy $5$. $96$ chỉ gồm các thừa số $2$ và $3$." Còn phải kiểm $5^{96}\equiv1$, và điều này có ngay, vì $96$ là $-1$ nên bình phương của nó là $1$. Lúc nửa đường và lúc một phần ba đường đều không gặp $1$, vậy chuyến đi trọn vòng. 2. Muộn nhất là sau $48$ bước, chuyến đi đã về $1$. Điều đó không nói gì về $97$, chỉ nhắc ta phải chọn bước nhân khác. 3. Người ta sẽ nhìn vào lúc nửa đường và lúc một phần mười lăm đường, mà quên lúc một phần ba và một phần năm. Một chuyến đi quay đúng ba vòng sẽ không bị phát hiện, nên lá thư chẳng chứng minh được gì.
:::

## Ghi chú lịch sử

**Ba mươi chín chữ số tính tay.** Năm 1876, Édouard Lucas chứng minh rằng $2^{127}-1$ là số nguyên tố. Số ấy có $39$ chữ số, và cho tới thời máy tính điện tử, không ai biết số nguyên tố nào lớn hơn. Lucas đã thấy cách lật ngược câu hỏi của Fermat, để câu trả lời trở thành một chứng minh. Derrick Henry Lehmer hoàn thiện phương pháp vào năm 1930, và ngày nay nó mang tên cả hai người. Gần một trăm năm sau Lucas, câu hỏi đổi đi một chút. Năm 1974, Vaughan Pratt nhận ra rằng số nguyên tố nào cũng có một chứng chỉ ngắn, kiểm lại rất nhanh. Chuyến đi với ba lần nhìn cũng là một chứng chỉ như thế.

*Nguồn: MacTutor History of Mathematics, "François Édouard Anatole Lucas" và "Prime numbers". M. Agrawal, N. Kayal và N. Saxena, "PRIMES is in P", phần mở đầu. GIMPS, thông báo ngày 21 tháng 10 năm 2024.*

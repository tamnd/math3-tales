---
title: Xưởng thực hành bên ô cửa sổ
form: 2
quote: "Bốn giờ tôi về. Ai là số nguyên tố thì đợi. Ai không phải thì coi như vừa đi dạo một vòng."
by: "Giấy dán trên ô cửa sổ đóng kín"
---

Bác gác cửa xuống xưởng lấy rơm, đi về cũng mất cả buổi chiều. Trên ghế của bác còn con dấu, hộp huy hiệu và một túi đậu khô mà bác vẫn đem ra đếm những lúc vắng khách. Bảy cái cốc úp trên bậu cửa sổ cho ráo nước. Bên ngoài, hàng người xếp dài như mọi ngày. Phải có người ngồi trông đến bốn giờ, mà bạn thì đang ở đây. Alice và Oliver giúp bạn một tay. Cô bé gọi khách vào, còn cậu bé viết các mẩu giấy ghi câu hỏi.

## Phòng thí nghiệm

### 1. Dải giấy bị gấp

Có bốn vị khách xin huy hiệu: $2047$, $1729$, $577$ và $1105$. Chỉ một số là số nguyên tố. Bạn hỏi vị khách $n$ bằng một số nhỏ gọi là cơ số. Hỏi với cơ số $2$ nghĩa là bảo máy tính $2^{n-1}$ modulo $n$. Máy lấy phần lẻ của $n-1$ làm số mũ đầu tiên, rồi bình phương mãi, được số dư nào thì in lên dải giấy. Với $1105$ ta có $1104=16\cdot69$, nên máy bắt đầu từ $2^{69}$ rồi bình phương bốn lần. Nhưng cả bốn vị đã lễ phép gấp dải giấy lại, chỉ chừa cho bạn thấy số cuối cùng.

::: {.play #folded-strip}
![](figs/01-vi.svg)

**Số nào trong bốn số là số nguyên tố, và bạn cần hỏi mấy câu?** Hãy xem các dải giấy đang gấp ứng với cơ số $2$ và đoán thử. Sau đó mở ra, và nếu cần thì hỏi thêm với cơ số khác.

Trên giấy thì đây là trò chơi với một người chưa đọc trang này. Bạn chép tám dải giấy ở cuối phần lời giải, mỗi dải một mảnh giấy, có ghi tên vị khách và cơ số, rồi gấp lại sao cho chỉ còn thấy số cuối. Người kia được mở ba dải, sau đó phải nói số nào là số nguyên tố. Nói đúng thì người ấy thắng, nói sai thì bạn thắng.
:::

Đoán xong rồi hãy đọc tiếp. Trên dải giấy của số nguyên tố, đứng ngay trước số $1$ đầu tiên phải là $n-1$, trừ khi vừa mở đầu đã là $1$. Đó là chỗ cần nhìn, và nếp gấp che mất đúng chỗ ấy. Với cơ số $2$, dải giấy đang gấp chỉ cho thấy nó dài bao nhiêu và số $1$ ở cuối.

Mở ra thì ở chỗ ấy, dải của $1729$ ghi $1065$, còn dải của $1105$ ghi $781$. Cả hai đều là căn giả, nên hai vị khách ấy là hợp số. Lấy căn giả bớt đi $1$ thì còn tìm được cả ước: $\gcd(1064,1729)=133$ và $\gcd(780,1105)=65$.

Riêng $2047$ thì mở giấy ra vẫn lọt qua câu hỏi với cơ số $2$. Cơ số $3$ mới chặn được nó, vì ở đó số cuối cùng là $1013$. Vậy các dải giấy cho bạn biết chắc chắn ba vị là hợp số. Còn $577$ là số nguyên tố thì bạn biết chỉ vì chúng tôi đã mách rằng trong bốn số có một số như thế.

### 2. Một trăm hạt đậu, bớt đi chín

Lấy $100$ hạt đậu, hoặc đồng xu, hoặc bánh quy nhỏ, xếp thành hình vuông mười hàng mười. Bây giờ bớt đi chín hạt, là một hình vuông ba nhân ba ở góc. Còn lại $91$ hạt. Có xếp được thành hình chữ nhật nhiều hơn một hàng mà không thừa hạt nào không? Không cần làm phép chia, cứ đẩy thử!

![Hình 1. Xoay ba hàng ngắn rồi đặt sang bên cạnh. Vẫn đủ 91 hạt.](figs/02-vi.svg)

Bảy hàng vẫn đủ mười hạt. Ba hàng bị khuyết thì còn bảy hạt mỗi hàng. Xoay ba hàng này cho thành ba cột bảy hạt rồi ghép vào bên cạnh. Thế là được bảy hàng, mỗi hàng mười ba hạt, vậy $91=7\cdot13$. Ta chưa phải thử một ước nào.

Hãy làm như thế với các số lẻ khác. Xếp hình vuông nhỏ nhất đủ chứa số đậu ấy, rồi xem phần dôi ra có xếp được thành hình vuông không. Nếu không thì lấy hình vuông lớn hơn một bậc.

| Số hạt | Hình vuông dùng được | Bớt hình vuông | Hình chữ nhật |
|---:|---:|---:|---|
| 91 | $10\cdot10$ | $3\cdot3$ | $7\cdot13$ |
| 77 | $9\cdot9$ | $2\cdot2$ | $7\cdot11$ |
| 119 | $12\cdot12$ | $5\cdot5$ | $7\cdot17$ |
| 97 | $49\cdot49$ | $48\cdot48$ | $1\cdot97$ |

Dòng cuối cần tới $2401$ hạt đậu, nên bạn đừng xếp thì hơn. Nó chỉ cho một hàng dài, mà xếp một hàng thì số lẻ nào chẳng được. Liệu $97$ có hình chữ nhật nhiều hàng hơn không? Hai hàng thì không thể, vì $97$ là số lẻ. Nếu có từ ba hàng trở lên thì mỗi hàng nhiều nhất $32$ hạt. Cạnh hình vuông là số đứng giữa hai cạnh của hình chữ nhật, như $10$ đứng giữa $7$ và $13$. Vậy ở đây cạnh ấy nhiều nhất là $17$. Các hình vuông từ $10\cdot10$ đến $17\cdot17$ thừa ra $3$, $24$, $47$, $72$, $99$, $128$, $159$ và $192$ hạt, không số nào là số chính phương. Vậy $97$ là số nguyên tố. Gặp số nguyên tố lớn thì cách này lâu quá.

### 3. Cái cốc nào cũng được ghé

Xếp bảy cái cốc thành vòng tròn, đánh số từ $0$ đến $6$, không có bút viết lên cốc thì dán giấy. Bỏ một hạt đậu vào cốc $1$. Mỗi lượt, lấy số của cốc nhân với $3$, bớt dần từng $7$ cho tới khi còn dưới $7$, rồi chuyển hạt đậu sang cốc ấy. Trước khi về lại cốc $1$, hạt đậu ghé những cốc nào? Sau đó thử với chín cốc. Bạn có tìm được bước nhân nào ghé đủ mọi cốc, trừ cốc $0$, không?

![Hình 2. Với bảy cốc, bước "nhân 3" ghé mọi cốc trừ cốc 0. Với chín cốc, bước "nhân 2" bỏ sót cốc 3 và cốc 6.](figs/03-vi.svg)

| Bước | nhân 2 | nhân 3 | nhân 4 | nhân 5 |
|---|---:|---:|---:|---:|
| Bảy cốc: số cốc đã ghé, trừ cốc 0 | 3 | **6** | 3 | **6** |
| Chín cốc: số cốc đã ghé, trừ cốc 0 | 6 | 2, rồi kẹt ở cốc 0 | 3 | 6 |

Với chín cốc, bạn cứ thử hết các bước cho tới "nhân $8$", chẳng bước nào ghé đủ tám cốc. Cốc $3$ và cốc $6$ mang bội của $3$, mà $9$ cũng là bội của $3$. Hạt đậu đã vào đó thì chỉ quanh quẩn ở các bội của $3$, không bao giờ về được cốc $1$. Muốn ghé khắp lượt rồi còn về tới nhà thì trên vòng không được có cái bẫy nào như thế, nghĩa là số cốc phải là số nguyên tố.

Bây giờ lấy mười một cốc và bước "nhân $2$". Hạt đậu đi mười lượt mới hết vòng, bạn đếm hết cũng được. Nhưng chỉ cần nhìn ba lần là đủ. Sau mười lượt, hạt đậu phải ở cốc $1$, và đúng là thế, vì $2^{10}=1024=93\cdot11+1$. Nếu vòng ngắn hơn thì trong mười lượt nó lặp lại hai, năm hoặc mười lần. Khi đó sau $5$ lượt hoặc sau $2$ lượt hạt đậu cũng phải ở cốc $1$. Nhưng sau $5$ lượt nó ở cốc $10$, còn sau $2$ lượt nó ở cốc $4$. Vậy vòng đi đã trọn, và $11$ là số nguyên tố. Đây chính là tờ chứng chỉ ở truyện 5, xếp bằng cốc.

## Câu đố

Mấy câu đầu dễ. Đến ba câu cuối thì nên ngồi xuống.

1. Bác gác cửa bán $3^{100}$ modulo $101$. Nếu bác bình phương liên tiếp rồi lấy những bậc cần dùng thì phải làm mấy phép nhân? Số dư là bao nhiêu?
2. Số $15$ đến trước cửa sổ. Với câu hỏi cũ $a^{14}$, nó trả lời thế nào khi cơ số là $4$, và khi cơ số là $2$? Nó có được huy hiệu không?
3. Một vị khách là số lẻ $n$ được hỏi $2^{n-1}$ dư bao nhiêu, và trả lời $64$. Bạn biết gì về $n$, và chưa biết gì?
4. Số $91$ lễ phép xin chỉ hỏi nó với hai cơ số $1$ và $90$. Vì sao bạn nên từ chối?
5. Một hợp số lọt qua một câu hỏi Miller-Rabin ngẫu nhiên với xác suất nhiều nhất $\frac14$. Phải hỏi bao nhiêu câu độc lập để xác suất xuống dưới một phần triệu?
6. Hãy viết lá thư cho số $13$: chọn bước nhân nào, và phải nhìn vào những lúc nào.
7. Một ổ khóa mang số $8633$. Hãy mở nó bằng những hạt đậu trong đầu.
8. Ổ khóa thứ hai mang số $9797$, và nó có chung một số nguyên tố với ổ khóa ở câu 7. Hãy tìm cả hai số nguyên tố của nó mà không thử ước nào.
9. Một chiếc hộp nhỏ mang số $15$ và ghi: nâng lên lũy thừa $3$. Có người đã khóa lá thư $2$ bỏ vào đó. Trong hộp là số nào? Số mũ nào mở được, và chiếc hộp này hỏng ở chỗ nào?
10. Alice cũng có một chiếc hộp, số $33$, số mũ công khai $3$ và số mũ riêng $7$. Cô dùng nó thế nào để ký lên số $4$, sao cho ai cũng thấy đúng là của cô?

::: {.answers}
**Lời giải.**

1. $100=64+32+4$. Có sáu lần bình phương và hai phép nhân nữa, vậy là tám. Số dư là $1$, đúng như Fermat nói, vì $101$ là số nguyên tố.
2. $4^{14}$ dư $1$, vì ngay $4^2=16$ đã dư $1$. Với cơ số $4$ thì nó được huy hiệu. $2^{14}=16\,384$ dư $4$, vậy là không được.
3. $n$ là hợp số, vì số nguyên tố khác $2$ thì phải trả lời $1$. Bạn chưa biết ước nào của nó. Chẳng hạn $91$ là một vị khách như thế.
4. Số $1$ nâng lên lũy thừa nào cũng là $1$. Ở bàn này $90$ là $-1$, mà số mũ $90$ chẵn nên lại ra $1$. Số lẻ $n$ nào cũng qua được với hai cơ số $1$ và $n-1$, nên chúng chẳng cho ta biết điều gì.
5. Mười câu. $4^{10}=1\,048\,576$, còn $4^9$ thì chưa tới một triệu. Câu nào cũng phải bốc thăm.
6. "Lấy bước nhân $2$. $12$ chỉ gồm các số nguyên tố $2$ và $3$." Người nhận kiểm tra $2^{12}\equiv1$, rồi ở nửa đường $2^6\equiv12$, và ở một phần ba đường $2^4\equiv3$. Hai số sau khác $1$ nên chuyến đi trọn vòng, và $13$ là số nguyên tố.
7. $93^2=8649$ thừa $16=4^2$. Vậy $8633=(93-4)(93+4)=89\cdot97$.
8. Số nguyên tố chung là $\gcd(8633,9797)$. Cứ chia lấy dư: $9797-8633=1164$, rồi $8633=7\cdot1164+485$, $1164=2\cdot485+194$, $485=2\cdot194+97$, và $194$ chia hết cho $97$. Vậy số nguyên tố ấy là $97$, và $9797=97\cdot101$.
9. Trong hộp là $2^3=8$. Vì $15=3\cdot5$ nên cứ $2\cdot4=8$ bước là hết vòng, mà $3\cdot3=9=8+1$. Vậy chính số mũ $3$ mở được hộp: $8^3=512$ dư $2$. Thành ra tờ giấy trên hộp chỉ cho mọi người cách mở. Với số $15$ thì số mũ nào dùng được cũng mắc lỗi này. Số mũ $e$ dùng được thì phải lẻ, mà $e$ lẻ thì $e\cdot e$ luôn hơn một bội của $8$ đúng một, như $9$, $25$ và $49$.
10. Cô dùng số mũ riêng trước. $4^7$ dư $16$, và cô gửi số $4$ kèm với số $16$. Ai cũng nâng được $16$ lên lũy thừa công khai $3$, ra $16^3=4096=124\cdot33+4$, tức là $4$. Chỉ người biết số $7$ mới làm ra được số $16$ khớp như vậy. Với $33$ thì ai cũng tìm được số $7$, nên chữ ký thật cần một số thật dài. Chữ ký thật còn phải theo thêm những quy tắc khác, cũng như chiếc hộp thật.

**Tám dải giấy của trò chơi đầu tiên.** Dải nào cũng dừng ở số mũ $n-1$.

| Khách | Dải giấy với cơ số 2 | Dải giấy với cơ số 3 |
|---|---|---|
| 2047 | 1, 1: ở lại | 1565, 1013: **ra về** |
| 1729 | 645, 1065, 1, 1, 1, 1, 1: **ra về** | 664, 1, 1, 1, 1, 1, 1: **ra về** |
| 577 | 512, 186, 553, 576, 1, 1, 1: ở lại | 65, 186, 553, 576, 1, 1, 1: ở lại |
| 1105 | 967, 259, 781, 1, 1: **ra về** | 1093, 144, 846, 781, 1: **ra về** |
:::

Câu 10 chính là điều Alice còn thiếu khi đứng trên bậc thềm. Khóa thư và ký tên là cùng một chuyến đi, chỉ khác chỗ bắt đầu.

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải dè chừng |
|---|---|---|
| Một lũy thừa giá bao nhiêu? | Cứ bình phương liên tiếp: nhiều nhất khoảng hai phép nhân cho mỗi chữ số nhị phân của số mũ | Nhân xong phải lấy số dư ngay, không thì số dài vô tận |
| $n$ có phải hợp số không? | Nếu $a^{n-1}$ không dư $1$ thì đúng là hợp số, với mọi $a$ không chia hết cho $n$ | Dư $1$ thì chưa chứng minh được gì: có $341$, và có $561$ với mọi cơ số không có ước chung với nó |
| Hỏi thế nào cho kỹ hơn? | Miller-Rabin: nhìn chỗ ngay trước số $1$ đầu tiên | Phải bốc thăm cơ số và hỏi nhiều lần |
| Chứng minh $n$ là số nguyên tố thế nào? | Một chuyến đi $n-1$ bước, kiểm tra ở vài thời điểm | Phải biết các ước nguyên tố của $n-1$ |
| Tìm một ước bằng cách nào? | Lát gạch, bàn ẩn, hai người đi bộ | Cách nào cũng có những số làm nó kẹt |
| Quy tắc ai cũng biết thì khóa thế nào? | $c\equiv m^e$, và $c^d\equiv m\pmod{pq}$ | Cần hai số nguyên tố lớn, bốc ngẫu nhiên. Chưa ai chứng minh rằng không tách nhanh được $pq$ |

::: {.verse}
**Trước bốn giờ chiều**

| Dải dài mở hết cả ra,
|     Số hai cho lọt, chắc là đã xong?
| Ba còn chặn đó, chớ mong,
|     Đậu tìm cặp ước nằm trong số này.
| Hạt đi khắp cốc mới hay
|     Rằng không ai giấu trong tay cặp nào.
:::

## Cánh cửa tiếp theo

Bốn giờ, bác gác cửa về với một xe rơm. Bác xem lại các huy hiệu và gật đầu. Chỉ có một mẩu giấy trên bàn là không ổn. Oliver định chép lại câu hỏi cũ, rằng $2^{n-1}-1$ có chia hết cho $n$ không. Cậu vội quá nên chép sót, thành ra trên giấy là: *$2^n-1$ có chia hết cho $n$ không?* Với $n=1$ thì có, nhưng số nào mà chẳng chia hết cho $1$. Câu ấy hỏi về các số lớn hơn $1$. Số chẵn $n$ thì không được, vì $2^n-1$ là số lẻ.

Mà cậu đã đem câu ấy ra hỏi các số lẻ, hết vị này đến vị khác.

| $n$ | 3 | 5 | 7 | 9 | 11 | 13 | 15 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Số dư của $2^n$ modulo $n$ | 2 | 2 | 2 | 8 | 2 | 2 | 8 |

Muốn chia hết thì số dư phải là $1$. Các số nguyên tố đều trả lời $2$, và điều này dễ hiểu: lũy thừa ngay trước đó dư $1$, nhân đôi lên thành $2$. Nhưng những số khác cũng chẳng số nào trả lời $1$.

![Hình 3. Số dư của 2 lũy thừa n, với các số lẻ n từ 3 đến 35. Trên vạch số 1 không có ai.](figs/04-vi.svg)

Oliver hỏi tiếp tới tận $99$ mà vẫn không gặp ai. Vị khách nào thì bác gác cửa cũng xét giúp cậu được, giá một lũy thừa. Nhưng mẩu giấy hỏi về tất cả, mà hàng người thì không có đuôi. Alice bỏ mẩu giấy vào túi. Gặp một câu đố chẳng vừa với món đồ nghề nào thì phải làm sao?

---
title: Từ bảy lên bốn mươi chín
form: 2
quote: "Chìa khóa thì an toàn lắm. Treo ngay trong kho, mà kho thì có ai vào được đâu."
by: "Một dòng trong sổ tay nhà bếp của Domgrun"
---

Chìa khóa kho thức ăn treo trên đinh. Điều đó thì nhìn qua lỗ khóa là thấy, và Oliver, Alice, bà Domgrun mỗi người đã nhìn hai lần. Cái đinh ở bên trong. Cánh cửa thì ở bên ngoài, đóng chặt.

Phòng những hôm như thế, cửa còn có một ổ khóa thứ hai. Ổ khóa có bốn vòng số, mỗi vòng ghi các chữ số từ $0$ đến $6$. Bà Domgrun quên mất dãy số rồi. May mà người thợ làm khóa hiểu tính các đầu bếp, nên đã khắc sẵn một quy tắc ở mặt dưới. *Nhân số của tôi với chính nó rồi chia cho 2401 thì dư 2.*

Mỗi vòng có bảy chữ số, nên ở đây ta đếm theo bảy. Vòng ngoài cùng bên phải tính hàng đơn vị, vòng kế bên tính hàng bảy, rồi đến hàng bốn mươi chín, còn vòng ngoài cùng bên trái tính hàng ba trăm bốn mươi ba. Tất cả có $7\cdot7\cdot7\cdot7=2401$ số $x$, và ổ khóa đòi $x^2\equiv2\pmod{2401}$. Oliver bắt đầu từ $0000$ rồi vặn sang $0001$. Hai tiếng nữa là đến bữa tối. Có cách nào tìm số ấy theo từng vòng một không?

## Một vòng, rồi vòng kế tiếp

Cô bé Alice chỉ nhìn vòng ngoài cùng bên phải. Nếu $x^2$ chia cho $2401$ dư $2$ thì chia cho $7$ cũng dư $2$, vì $2401$ chia hết cho $7$. Mà với $7$ thì chỉ vòng cuối cùng này là đáng kể. Lời đáp ở đó là $3$ và $4$, như với ông khách xin bánh trong truyện trước. Cô vặn vòng cuối về $3$.

Đến vòng thứ hai. Nếu vòng này chỉ chữ số $t$ thì hai vòng cuối cho số $3+7t$. Có bảy số như vậy, và cô tính bình phương của từng số modulo $49$.

| Vòng thứ hai $t$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Số $3+7t$ | 3 | 10 | 17 | 24 | 31 | 38 | 45 |
| Bình phương modulo $49$ | 9 | 2 | 44 | 37 | 30 | 23 | 16 |

![Hình 1. Bảy số có chữ số cuối là 3 và số dư của bình phương khi chia cho 49. Chỉ một số cho số dư 2.](figs/01-vi.svg)

Đúng một số thỏa mãn, đó là $10$, vì $100=2\cdot49+2$. Vậy vòng thứ hai chỉ $1$. Bốn vòng thành bốn câu hỏi nhỏ, mỗi câu thử bảy lần, thay cho một câu hỏi phải thử $2401$ lần. Đưa một nghiệm từ $7$ lên $49$, rồi từ $49$ lên $343$, gọi là **nâng nghiệm**. Kết quả bảo đảm rằng cách này thành công có tên là **bổ đề Hensel**. Bổ đề là một định lý nhỏ, người ta cất sẵn trong ngăn kéo để dùng cho những định lý lớn hơn.

::: {.verse}
**Chìa khóa ở bên trong**

| Chìa khóa treo ở trong phòng,
| Cửa thì khép chặt, đứng trông bên ngoài.
| Hai nghìn lần thử, còn dài,
| Chỉnh riêng một chiếc, hỏi vài câu thôi.
| Vòng bên phải đã đúng rồi,
| Kế bên một chiếc, lại ngồi tính ra.
| Bốn lần như thế trôi qua,
| Cửa kêu một tiếng, thế là mở toang.
:::

## Hai dải và một góc

Trong bảng trên, từ số này sang số kế tiếp, bình phương giảm đi $7$: $9$, rồi $2$, rồi $44$ tức là $-5$. Nếu biết vì sao thì đến bảy lần thử cũng khỏi cần. Hãy vẽ một hình vuông có cạnh $3+7t$ rồi cắt ra.

![Hình 2. Hình vuông cạnh 3 + 7t. Góc bên phải bằng 49 nhân t nhân t, và modulo 49 thì góc ấy bằng 0. Còn lại hai dải.](figs/02-vi.svg)

$$(3+7t)^2=9+2\cdot3\cdot7t+49t^2$$

Góc $49t^2$ là bội của $49$, nên modulo $49$ thì bỏ đi được. Phần còn lại không có $t^2$. Ổ khóa đòi $9+42t\equiv2$, tức là $7+42t\equiv0\pmod{49}$. Mọi số ở đây đều là bội của $7$. Ta chia cho $7$, và môđun cũng chia theo:

$$1+6t\equiv0\pmod7$$

Đây là một câu hỏi bậc $1$, giống các câu hỏi về sợi dây chuông. Vì $6$ khả nghịch modulo $7$ nên có đúng một lời đáp, $t=1$.

Vòng thứ ba cũng làm như thế. Lấy $10+49t$. Modulo $343$, bình phương của số này là $100+20\cdot49t$, vì góc $49^2t^2$ là bội của $343$. Trừ $2$ rồi chia cho $49$, ta còn $2+20t\equiv0\pmod7$, và $t=2$. Số lúc này là $10+2\cdot49=108$. Vòng thứ tư cho $34+216t\equiv0\pmod7$, nên $t=6$, và $108+6\cdot343=2166$.

| Số vòng | Môđun | Câu hỏi cho $t$ modulo $7$ | $t$ | Số tìm được |
|---:|---:|---|---:|---:|
| 1 | 7 | $x^2\equiv2$ | | 3 |
| 2 | 49 | $1+6t\equiv0$ | 1 | 10 |
| 3 | 343 | $2+20t\equiv0$ | 2 | 108 |
| 4 | 2401 | $34+216t\equiv0$ | 6 | 2166 |

Ở mỗi vòng, số đứng trước $t$ gấp đôi số vừa tìm được: $6$, $20$, $216$. Modulo $7$ thì lần nào cũng là $6$, vì chữ số cuối không đổi nữa. Vì thế bước nào cũng có đúng một lời đáp, và muốn đi tiếp bao nhiêu vòng cũng được.

![Hình 3. Hai cách mở ổ khóa. Từ chữ số cuối 3 chỉ có một đường đi sang trái, từ chữ số cuối 4 cũng vậy.](figs/03-vi.svg)

Alice vặn các vòng về $6213$, và ổ khóa mở. Lúc ấy Oliver mới đến $0032$. Nếu cứ vặn tiếp thì cậu sẽ gặp $0454$, con đường bắt đầu từ chữ số $4$, và số ấy cũng mở được khóa. Hai số này là $2166$ và $235$. Cộng lại thành $2401$, vừa đúng cả ổ khóa, vì nếu $x$ là nghiệm thì $-x$ cũng là nghiệm.

## Một quy tắc không bao giờ mở được

Bà Domgrun muốn đổi ngay sang một quy tắc khác, chưa ai trông thấy. Giáo sư đề nghị $x^2\equiv7$. Alice tìm chữ số cuối, và cô được $0$.

"Thế thì khóa này không bao giờ mở nữa," Oliver nói, sau khi đã chán vặn vòng số. "Bình phương mà có một số bảy thì số kia cũng có số bảy, thành ra bình phương phải có tới hai."

Cậu nói đúng. Số có chữ số cuối bằng $0$ là $7t$, và bình phương $49t^2$ thì bằng $0$ modulo $49$, với mọi $t$. Không khi nào ra $7$. Nghiệm $0$ đúng modulo $7$ nhưng không nâng lên được. Còn với quy tắc $x^2\equiv0$ thì ngược lại: cả bảy số $0,7,14,\dots,42$ đều đúng modulo $49$, và tên trộm nào cũng vào được.

Cứ nhìn hai dải là biết hỏng ở đâu. Với nghiệm $3$, số dải là $2\cdot3$, còn với nghiệm $0$ là $2\cdot0$. Không có dải nào thì vặn vòng số cũng chẳng thay đổi gì. Khi ấy hoặc cả bảy chữ số đều đúng, hoặc không chữ số nào đúng.

Đến đây cũng nói được vì sao hôm nọ có bốn người khách mà chỉ có hai chiếc đĩa. Modulo $2$, câu hỏi $x^2\equiv1$ có nghiệm $1$. Số dải là $2\cdot1$, và modulo $2$ thì bằng $0$. Vì vậy mỗi nghiệm hoặc có hai con, hoặc không có con nào.

![Hình 4. Các nghiệm của câu hỏi chia bánh ở bàn 2, 4, 8 và 16 ghế. Mỗi số có hai con hoặc không có con nào. Từ tám ghế trở đi thì có bốn nghiệm.](figs/04-vi.svg)

Ở bàn mười sáu ghế, $3$ và $5$ không có con, còn $1$ và $7$ mỗi số có hai. Tổng cộng vẫn là bốn.

## Khay bánh nướng

Trong kho có bánh nướng cho bữa tiệc, xếp trên một chiếc khay vuông, phủ khăn. Tờ hóa đơn bị một vết mứt che mất phần đầu của con số. Phần cuối còn đọc được: $041$. Mỗi hàng có bao nhiêu chiếc bánh?

Đó là câu hỏi $x^2\equiv41\pmod{1000}$. Theo truyện về hai mặt số, câu hỏi này tách ra được, vì $1000=8\cdot125$ và hai phần ấy nguyên tố cùng nhau. Modulo $8$, bình phương phải bằng $1$, và số lẻ nào cũng thỏa mãn. Với $125$ thì ta bắt đầu từ $5$, ở đó $x^2\equiv1$. Nghiệm $1$ nâng lên thành $21$, rồi thành $71$, và $71^2=5041$. Nghiệm kế tiếp là $179$, mà không kho nào chứa nổi chiếc khay cỡ ấy. Alice lật khăn lên và đếm: $71$.

Gặp môđun nào ta cũng làm được như vậy. Tách môđun thành các lũy thừa của số nguyên tố, dò nghiệm modulo từng số nguyên tố, nâng nghiệm lên, rồi ghép lại. Chỉ phải dò với những số nhỏ.

## Con đường đã đi

![Hình 5. Từ cánh cửa đóng đến một số không có điểm cuối.](figs/05-vi.svg)

Giáo sư không vào ăn bánh. Ông ngồi ở cầu thang với ổ khóa cũ và một hộp vòng số lấy trong xưởng, lắp thêm hết vòng này đến vòng khác vào bên trái. Sau $6213$ là $16213$, rồi $216213$. Vòng mới nào cũng có đúng một chữ số hợp, còn các vòng cũ thì đứng yên. Khi hộp đã rỗng, ổ khóa có chín vòng, và ông hỏi xem còn hộp thứ hai không.

![Hình 6. Ổ khóa của giáo sư sau chín vòng. Đọc theo cách đếm bảy, bình phương của số này dư 2 trên tất cả các vòng đang có.](figs/06-vi.svg)

Một dãy chữ số có điểm cuối ở bên phải và kéo dài mãi sang trái là một loại số mới, gọi là **số 7-adic**. Bình phương của số này bằng $2$ trên mọi vòng cùng một lúc. Không phân số nào làm được như thế.

::: {.verse}
**Thêm một vòng nữa**

| Ông lắp thêm một vòng,
| Rồi một vòng nữa thôi.
| Trong xưởng đã hết sạch,
| Ông vẫn chưa chịu ngồi.
|
| Vòng bên phải giữ nguyên,
| Vòng bên trái nối dài.
| Con số không điểm cuối,
| Vẫn bình phương thành hai.
:::

Với ổ khóa một nghìn vòng, ông sẽ phải đi một nghìn bước. Alice nhớ tới chiếc bàn dài trên lầu có chín mươi bảy ghế. Ở đó, mỗi tối lọ muối lại chuyển đến ghế có số gấp ba số ghế cũ, và bà Domgrun muốn biết tối thứ $1000$ lọ muối ở đâu. Đường dài như vậy, có buộc phải đi từng bước một không?

## Bí mật toán học

> **Nâng lên.** Cho $p$ là số nguyên tố, $k\ge1$, và $f$ là đa thức có $f(a)\equiv0\pmod{p^k}$. Các số $a+p^kt$ với $t=0,1,\dots,p-1$ là các số nâng của $a$ lên $p^{k+1}$.
>
> **Các dải.** $f(a+p^kt)\equiv f(a)+p^kt\cdot f'(a)\pmod{p^{k+1}}$.
>
> **Bổ đề Hensel.** Nếu $p$ không chia hết $f'(a)$ thì có đúng một số nâng của $a$ là nghiệm modulo $p^{k+1}$. Số $t$ của nghiệm ấy thỏa mãn $f(a)/p^k+t\,f'(a)\equiv0\pmod p$. Vì vậy nghiệm nâng được lên mọi lũy thừa của $p$, và chỉ theo một cách.
>
> **Khi không có dải.** Nếu $p$ chia hết $f'(a)$ thì cả $p$ số nâng đều là nghiệm khi $f(a)\equiv0\pmod{p^{k+1}}$, còn nếu không thì không số nào là nghiệm.

Cách đọc các ký hiệu: $f'(a)$ đọc là "f phẩy của a" và chỉ số dải. Với $x^2$ đó là $2a$, với $x^3$ là $3a^2$, với $x^m$ là $m\,a^{m-1}$, với một số cố định là $0$, còn với một tổng thì cộng lại. Trong Giải tích, quy tắc này được gọi là đạo hàm. Lũy thừa $p^k$ là tích của $k$ thừa số $p$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Nâng nghiệm | Vặn từng vòng số một | Đi từ $p$ lên $p^2$, $p^3$ và xa hơn |
| Hai dải và một góc | Góc bỏ đi được | Biến bình phương thành câu hỏi bậc $1$ |
| $f'(a)$ khả nghịch | Mỗi vòng một chữ số đúng | Biết chỉ có một cách nâng |
| $f'(a)$ bằng $0$ | Quy tắc không bao giờ mở được | Chờ đủ mọi con hoặc không con nào |
| Số 7-adic | Giáo sư ngồi ở cầu thang | Có tất cả các vòng cùng lúc |

## Thử nghĩ xem

1. Một ổ khóa có ba vòng số với các chữ số $0,1,2$ và quy tắc $x^2\equiv7\pmod{27}$. Chữ số cuối là $1$. Hãy tìm hai chữ số kia.
2. Một ổ khóa có các vòng số từ $0$ đến $4$ và quy tắc $x^2\equiv2$. Bạn phải thử bao nhiêu vòng?
3. Những $x$ nào từ $0$ đến $107$ có $x^2\equiv1\pmod{108}$? Hãy dùng $108=4\cdot27$.

::: {.answers}
**Lời giải.** 1. Modulo $9$: $(1+3t)^2\equiv1+6t\equiv7$, nên $6t\equiv6\pmod9$, chia cho $3$ thì $2t\equiv2\pmod3$ và $t=1$. Ta được số $4$. Modulo $27$: $(4+9t)^2\equiv16+72t\equiv7$, nên $9+72t\equiv0\pmod{27}$ và $1+8t\equiv0\pmod3$, vậy $t=1$. Ta được số $13$, trên ổ khóa là $111$, và $169=6\cdot27+7$. 2. Chỉ một vòng. Modulo $5$, các bình phương là $0,1,4,4,1$, không có $2$. Nếu có lời đáp cho nhiều vòng thì vòng cuối cùng cũng phải có lời đáp. 3. Modulo $4$, các nghiệm là $1$ và $3$. Modulo $3$, các nghiệm là $1$ và $2$, mỗi nghiệm có một cách nâng, và lên $27$ thì được $1$ và $26$. Ghép lại có bốn số: $1$, $53$, $55$ và $107$.
:::

## Ghi chú lịch sử

**Cuốn sách trong hiệu sách cũ.** Năm 1897, Kurt Hensel tìm ra những số mới của mình khi phỏng theo một phương pháp Weierstrass dùng cho hàm số: ông viết các số thành những dãy vô tận gồm các lũy thừa của một số nguyên tố. Năm 1913 ông xuất bản một cuốn sách về lý thuyết số. Một sinh viên tên là Helmut Hasse gặp cuốn sách ấy ở một hiệu sách cũ tại Göttingen, mua về, và mê đến nỗi năm 1920 chuyển hẳn sang Marburg để học với tác giả. Tháng Mười năm ấy, anh tìm ra khi nào thì một số phương trình có bình phương có nghiệm là phân số: đó là khi chúng có nghiệm trong mọi loại số của Hensel và trong các số thực. Nghĩa là anh hỏi riêng từng ổ khóa, rồi biết được về phân số.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Kurt Hensel" và "Helmut Hasse", MacTutor History of Mathematics Archive.*

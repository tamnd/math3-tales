---
title: Vị khách số 360
form: 2
quote: "Người ta dặn tôi mang theo tất cả các ước của mình, nên tôi để thằng em ở nhà."
by: "Số 360, trong phòng đợi"
---

Số 1 đã ngồi trong phòng đợi lâu hơn bất cứ ai, vì hễ có người bước vào là lại tưởng đó là cái giá treo mũ. Đầu đội ba chiếc mũ, lại bị treo thêm một cái ô ướt, số 1 vẫn ngồi im thin thít, chiếc va li bé tí đặt trên đầu gối. Dọc hai bên tường còn nhiều con số khác, con thì béo, con thì gầy, và con nào cũng có một chiếc va li. Trên cửa treo tấm biển: PHÒNG HỒ SƠ ƯỚC SỐ. XIN NÓI THẦM.

Alice và Oliver vốn không định vào phòng hồ sơ nào cả. Hai bạn gặp số 360 trên con đường qua xứ Đồi Chuông, đúng lúc vị khách ấy dừng lại lần thứ tư để xoa tay, và xách giúp va li lên tận cửa. Bây giờ cả hai muốn biết trong đó có gì mà nặng đến thế.

Một bà đi dép nỉ từ hành lang bước ra, không gây một tiếng động. Đó là bà trưởng phòng. Bà thì thầm rằng ở đây chẳng ai phải khai tên, vì mỗi con số đã là tên của chính mình. Sau lưng bà có năm quầy. Mỗi quầy chỉ có một câu hỏi, và khách nào đến cũng được hỏi đúng câu ấy.

"Hỏi xong thì người ta làm gì với câu trả lời ạ?" Alice thì thầm.

"Ghi lại," bà trưởng phòng thì thầm đáp. "Mỗi khách, mỗi quầy, một câu trả lời. Đến chiều là hiểu tính nhau cả."

## Một câu hỏi cho mọi con số

![Hình 1. Năm quầy, mỗi quầy một câu hỏi. Dưới câu hỏi là ký hiệu mà các nhà toán học dùng cho đáp số.](figs/01-vi.svg)

Quầy thứ nhất hỏi: quý khách có bao nhiêu ước? Số 12 chia hết cho 3, không còn dư, nên ta nói 3 là một **ước** của 12. Tất cả các ước của 12 là 1, 2, 3, 4, 6 và 12, nên vị khách 12 trả lời "sáu", người thư ký ghi số 6, rồi khách kế tiếp bước lên. Số 1 trả lời "một", số 5 trả lời "hai", và hàng khách cứ thế dài mãi không hết.

Những câu hỏi kiểu này có tên chung. **Hàm số học** là một quy tắc cho ứng với mỗi số 1, 2, 3, ... một đáp số, và đáp số ấy cũng là một con số. Đáp số của quầy thứ nhất cho số $n$ được viết là $\tau(n)$, bằng chữ tau Hy Lạp. Vậy là $\tau(12)=6$. Quy tắc như thế không cần có công thức. Chỉ cần ai đến cũng có đáp số, và khách cũ quay lại thì đáp số vẫn y như trước.

## Trong va li có gì?

Đến lượt số 360. Oliver xung phong giúp. Cậu chia 360 cho 1, cho 2, cho 3, và chợt thấy mình sẽ phải làm thế cho đến tận 360. Cậu đang ở số 17 thì Alice mở chiếc va li.

Mỗi số là một tích các số nguyên tố, và chỉ có một cách phân tích số ấy ra thừa số nguyên tố. Va li của một số đựng đúng những thừa số đó, mỗi thừa số khắc trên một khối gỗ riêng, số nào xuất hiện mấy lần thì có bấy nhiêu khối. Trong va li của 360 có sáu khối: 2, 2, 2, 3, 3 và 5. Hèn gì mà nặng.

Cô bé thử ý của mình với chiếc va li nhỏ hơn của 12, có các khối 2, 2 và 3. Lấy một ước bất kỳ của 12, chẳng hạn 4. Khi đó $12=4\cdot3$. Gộp các thừa số nguyên tố của 4 với các thừa số nguyên tố của 3 thì phải được đúng những khối của 12, vì 12 chỉ có một cách phân tích. Như vậy một ước không thể mang khối lạ từ ngoài vào. Ước là một chiếc túi nhỏ, xếp bằng những khối lấy trong va li. Ngược lại, túi nào xếp được cũng là một ước, vì những khối để lại làm thành thừa số kia.

![Hình 2. Tất cả những chiếc túi xếp được từ va li của 12. Sang phải một ô là thêm một khối 2, xuống dưới là thêm khối 3. Số to trong mỗi túi là tích của các khối.](figs/02-vi.svg)

Có bao nhiêu túi? Số 2 thì có thể không lấy khối nào, lấy một khối hoặc lấy hai khối, tức là ba cách chọn. Số 3 thì để lại hoặc mang đi, hai cách chọn. Ghép cách này với cách kia, ta có $3\cdot2=6$ túi. Chiếc túi rỗng là ước 1. Số nào cũng chia hết cho 1, và va li nào cũng xếp được một túi rỗng.

Có một chỗ dễ nhầm. Hai khối 2 giống hệt nhau. Ai xét từng khối một, mang đi hay để lại, sẽ đếm ra $2\cdot2\cdot2=8$ túi cho số 12, và như thế là thừa. Túi có một khối 2 bị đếm hai lần, túi có một khối 2 và khối 3 cũng vậy. Chỉ cần biết mỗi loại lấy mấy khối.

Với 360, có bốn cách chọn cho số 2, ba cách cho số 3 và hai cách cho số 5:

$$\tau(360)=4\cdot3\cdot2=24$$

Oliver vẫn đang ở số 17. Cậu đặt bút chì xuống và bảo rằng cậu cũng vừa định nói thế.

## Vị khách đứng sau

Ngay sau 360 là số 361. Oliver thấy mình đã thạo việc. Số lớn hơn ắt phải có nhiều ước hơn. Cậu đem chiếc bánh mì kẹp ra đánh cuộc.

Số 361 mở va li. Bên trong chỉ có hai khối: 19 và 19. Thế là được ba túi: túi rỗng, túi một khối, túi hai khối. Đáp số là 3, và Alice ăn chiếc bánh mì kẹp.

![Hình 3. Số ước của từng số từ 349 đến 371. Hai cột màu cam là của 360 và 361.](figs/03-vi.svg)

| Vị khách | Các khối trong va li | Số cách chọn | Số ước |
|---:|---|---|---:|
| 359 | 359 | $2$ | 2 |
| 360 | 2, 2, 2, 3, 3, 5 | $4\cdot3\cdot2$ | 24 |
| 361 | 19, 19 | $3$ | 3 |
| 364 | 2, 2, 7, 13 | $3\cdot2\cdot2$ | 12 |

Dãy cột này chẳng theo thứ tự nào. Trước 360 chưa có số nào đạt tới 24 ước, thế mà ngay sát bên trái, 359 là số nguyên tố và chỉ có 2 ước. Số to hay nhỏ không quyết định được mình có bao nhiêu ước. Cái quyết định là trong va li có những loại khối nào, mỗi loại mấy khối. Số 64 có sáu khối, nhưng toàn là khối 2, nên chỉ xếp được 7 túi. Số 30 có ba khối 2, 3 và 5, mà xếp được 8 túi.

::: {.verse}
**Trong phòng đợi**

| Ba trăm sáu chục thở than:
|     "Va li sáu khối, mang ngàn dặm xa."
| Khách bên cạnh đáp: "Thế à?
|     Tôi mang hai khối, cũng là khách thôi."
| "Hai mươi bốn ước của tôi!
|     Anh đây ba ước, kém rồi, biết chưa?"
| Khách kia thủng thẳng: "Xin thưa,
|     Ai chia gạo, muối, sớm trưa gọi ngài,
| Chia cam, chia quýt, chia khoai,
|     Còn tôi cứ ngủ, chẳng ai gọi gì."
:::

Ai cần đến đáp số ấy? Người phải xếp 360 chiếc ghế thành các hàng bằng nhau. Mỗi ước là một độ dài của hàng ghế, nên có 24 cách xếp. Với 361 chiếc ghế thì chỉ có ba cách: một hàng ngang dài, một hàng dọc dài, hoặc một hình vuông 19 nhân 19.

## Tổng các ước và những số lạ

Quầy thứ hai bảo khách cộng các ước lại. Tổng ấy ký hiệu là $\sigma$, chữ sigma Hy Lạp, nên $\sigma(12)=1+2+3+4+6+12=28$. Người thư ký đặt vị khách lên một bên cân, các ước nhỏ hơn lên bên kia. Các ước nhỏ hơn của 12 cộng lại được 16, nặng hơn chính số 12. Nhờ thế, người ta chia được mọi con số thành số nhẹ và số nặng.

Quầy thứ ba hỏi một chuyện khác: quý khách có bao nhiêu số lạ? Hai số **lạ nhau** khi hai va li không có số nguyên tố nào chung. Sách vở gọi đó là hai số **nguyên tố cùng nhau**. Vị khách 12 bước vào giữa một vòng 12 ngọn đèn, đánh số từ 1 đến 12. Đèn của số nào lạ với 12 thì bật sáng, và người thư ký đếm những ngọn đèn sáng.

![Hình 4. Bên trái, các ước của 12 đặt nối đuôi nhau. Bên phải, những ngọn đèn từ 1 đến 12. Đèn của các số lạ với 12 thì sáng.](figs/04-vi.svg)

Các đèn 1, 5, 7 và 11 sáng, vậy $\varphi(12)=4$. Ký hiệu này là chữ phi Hy Lạp. Biết số lạ thì đi vòng quanh rất tiện. Hãy đi theo vòng đèn, mỗi bước 5 ngọn: 5, 10, 3, 8, 1, 6, 11, 4, 9, 2, 7, 12. Thế là qua đủ mọi ngọn đèn. Còn mỗi bước 4 ngọn thì chỉ gặp 4, 8, 12, rồi lại 4. Những bước đi qua được hết mọi đèn chính là những số lạ với 12.

Hai số lạ nhau không nhất thiết là số nguyên tố. 8 và 9 lạ nhau, vì một bên chỉ có khối 2, bên kia chỉ có khối 3. Riêng số 1, với chiếc va li rỗng, lạ với tất cả mọi số. Có lẽ vì thế mà bị tưởng nhầm là giá treo mũ.

## Hai cái chuông và ba con dấu

Quầy thứ tư có hai cái chuông. Chuông nhỏ reo một tiếng cho mỗi *loại* số nguyên tố trong va li, chuông lớn reo một tiếng cho mỗi *khối*. Với 360, chuông nhỏ reo 3 tiếng, chuông lớn reo 6 tiếng. Viết bằng ký hiệu là $\omega(360)=3$ và $\Omega(360)=6$, tức chữ omega thường và chữ omega hoa. Hai chuông reo số tiếng bằng nhau khi và chỉ khi không có khối nào lặp lại. Số như thế gọi là số **không chứa thừa số chính phương** (lớn hơn 1), vì nếu có hai khối $p$ giống nhau thì số chính phương $p^2$ là một ước.

![Hình 5. Bốn chiếc va li. Khi hai chuông reo bằng nhau, con dấu là cộng hoặc trừ. Khi hai chuông reo khác nhau, con dấu là không gì cả.](figs/05-vi.svg)

Cô thư ký ở quầy thứ năm có ba con dấu: cộng, trừ và không gì cả. Cô ngó vào va li. Nếu có hai khối giống nhau, cô cầm con dấu thứ ba, và đáp số là $0$. Nếu các khối đều khác nhau, cô đếm chúng. Số khối chẵn thì đóng dấu cộng, tức là $1$, số khối lẻ thì đóng dấu trừ, tức là $-1$. Va li rỗng có 0 khối, mà 0 là số chẵn, nên $\mu(1)=1$. Ký hiệu này là chữ mu Hy Lạp.

Oliver nhìn 360 nhận con số $0$ và đoán rằng cô thư ký ngủ gật. Nhưng $0$ cũng là một đáp số. Đáp số ấy cho biết có hai khối giống nhau. Ba con dấu dùng để làm gì thì bà trưởng phòng chưa chịu nói. Bà chỉ thì thầm rằng sẽ có hôm ai đó bớt đi quá tay, và khi ấy họ sẽ mừng vì có chúng.

## Một trang sổ của phòng hồ sơ

Alice xin đáp số của mười hai vị khách đầu tiên và xếp chúng cạnh nhau.

![Hình 6. Đáp số của năm quầy cho các số từ 1 đến 12. Trong mỗi hàng, xanh càng đậm thì đáp số càng lớn. Ở hàng cuối, xanh là cộng, cam là trừ, xám là 0. Khung xanh lá đánh dấu các số nguyên tố.](figs/06-vi.svg)

Hãy nhìn các khung xanh lá. Khung nào cũng là chuyện ấy: 2 ước, tổng các ước hơn chính số ấy một đơn vị, số đèn sáng kém chính số ấy một đơn vị, chuông nhỏ reo một tiếng, và một dấu trừ. Số nguyên tố $p$ chỉ có một khối, nên chỉ xếp được hai túi, $1$ và $p$. Mọi số đứng trước đều lạ với $p$, vì chẳng số nào chứa nổi $p$.

| Quầy | Người thư ký nhìn vào đâu | 12 | 360 |
|---|---|---:|---:|
| 1. $\tau$ | những chiếc túi xếp được | 6 | 24 |
| 2. $\sigma$ | tổng của cả 6 hay cả 24 túi | 28 | 1170 |
| 3. $\varphi$ | đèn sáng, trong 12 hay 360 đèn | 4 | 96 |
| 4. $\omega$ và $\Omega$ | số loại, số khối | 2 và 3 | 3 và 6 |
| 5. $\mu$ | cộng, trừ hay không gì cả | $0$ | $0$ |

## Con đường đã đi

![Hình 7. Một vòng qua phòng hồ sơ.](figs/07-vi.svg)

Phòng đợi vắng dần. Hôm ấy 360 đã năm lần mở va li, năm lần xếp mọi thứ trở vào. Oliver, bàn tay vẫn còn đau vì xách hộ, thấy làm thế thì dở quá. Va li của 8 thì nhẹ, của 9 và của 5 cũng nhẹ, mà $8\cdot9\cdot5=360$. Có nhất thiết phải hỏi cả con số không? Hay có thể gửi ba chiếc va li nhẹ tới ba người thư ký cùng một lúc, rồi cuối cùng ghép các đáp số lại?

## Bí mật toán học

> **Định nghĩa.** **Hàm số học** là quy tắc cho ứng với mỗi số nguyên dương $n=1,2,3,\ldots$ một số $f(n)$.
>
> Viết $n=p_1^{a_1}p_2^{a_2}\cdots p_r^{a_r}$ với các số nguyên tố $p_1,\ldots,p_r$ khác nhau và $a_i\ge1$.
>
> **Số ước:** $\tau(n)=(a_1+1)(a_2+1)\cdots(a_r+1)$.
>
> **Tổng các ước:** $\sigma(n)=\displaystyle\sum_{d\mid n}d$. **Hàm Euler:** $\varphi(n)$ là số các số $k$ với $1\le k\le n$ nguyên tố cùng nhau với $n$.
>
> **Đếm số nguyên tố:** $\omega(n)=r$ và $\Omega(n)=a_1+\cdots+a_r$.
>
> **Hàm Möbius:** $\mu(1)=1$, $\mu(n)=(-1)^r$ nếu mọi $a_i=1$, và $\mu(n)=0$ nếu có một $a_i\ge2$. **Hàm Liouville:** $\lambda(n)=(-1)^{\Omega(n)}$.
>
> **Hàm von Mangoldt:** $\Lambda(n)=\log p$ nếu $n=p^a$ với $a\ge1$, và $\Lambda(n)=0$ trong các trường hợp còn lại.

Cách đọc: $p_1^{a_1}$ cho biết số nguyên tố $p_1$ nằm trong va li $a_1$ lần. Chữ $r$ là số loại. Ký hiệu $d\mid n$ đọc là "$d$ là ước của $n$", và $\sum_{d\mid n}$ nghĩa là "cộng theo mọi ước $d$ của $n$". Số $+1$ trong $a_1+1$ là cách chọn không lấy khối nào. Lũy thừa $(-1)^r$ bằng $1$ khi $r$ chẵn và bằng $-1$ khi $r$ lẻ. Hai hàm $\lambda$ và $\Lambda$ không có trong truyện. Hàm $\lambda$ của Liouville đóng dấu như $\mu$, nhưng không ngại các khối giống nhau, nên $\lambda(12)=-1$. Hàm $\Lambda$ của von Mangoldt chỉ trả lời khi mọi khối cùng một loại. Ở đây $\log$ là lôgarit tự nhiên, sách ở trường viết là $\ln$, và truyện 5.6 sẽ giải thích.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hàm số học | Một quầy với một câu hỏi | Cho mỗi số một đáp số |
| Ước | Một túi nhỏ xếp từ va li | Đếm mà không phải thử từng số |
| $\sigma$ | Các túi đặt lên cân | So một số với các ước của mình |
| Nguyên tố cùng nhau | Hai va li không có khối chung | Đếm xem có bao nhiêu số lạ, tức $\varphi$ |
| $\omega$ và $\Omega$ | Chuông nhỏ và chuông lớn | Tìm số có khối lặp lại |
| $\mu$ | Ba con dấu | Sửa những chỗ bị đếm hai lần |

## Thử nghĩ xem

1. Va li của số 175 đựng 5, 5, 7. Những đáp số nào của 175 giống của 12, và vì sao? Hãy nêu một quầy mà hai số nhận đáp số khác nhau.
2. Oliver muốn gặp một vị khách có đúng 2 ước, một vị có 3 ước và một vị có 1 ước. Va li của họ trông thế nào?
3. Phần lớn các số có số ước là số chẵn, vì các ước đi thành cặp: 3 đi với 4 trong $12=3\cdot4$. Những số nào có số ước là số lẻ?

::: {.answers}
**Lời giải.** 1. Cả hai đều có một loại xuất hiện hai lần và một loại xuất hiện một lần. Vì thế số ước đều là 6, hai chuông đều reo 2 và 3 tiếng, và con dấu đều cho $0$. Mấy người thư ký này nhìn vào cách các khối lặp lại, không để ý đó là số nguyên tố nào. Tổng các ước thì khác: 248 với 175 và 28 với 12. 2. Hai ước: chỉ một khối, tức là một số nguyên tố. Ba ước: hai khối giống nhau, như 9 hay 361. Một ước: va li rỗng, và chỉ số 1 mới có. 3. Các số chính phương. Một ước chỉ tự bắt cặp với mình khi đem nhân với chính nó, như 6 trong $36=6\cdot6$, và khi ấy có một ước đứng lẻ. Bởi vậy 361 có ba ước.
:::

## Ghi chú lịch sử

**Thành phố 5040 nóc nhà.** Trong tác phẩm *Luật pháp* của triết gia Platon, các nhân vật bàn chuyện lập một thành phố. Thành phố sẽ có 5040 chủ đất, vì con số ấy chia được theo rất nhiều cách. Số ấy chia hết cho mọi số từ 1 đến 10, nên thời chiến thì tiện chia quân, thời bình thì tiện thu thuế và giao kèo. Tất cả có 60 ước. Trong các số đến 12 chỉ có 11 là trục trặc. Chuyện ấy cũng dễ chữa, người nói bảo: bớt đi hai nhà. Quả thật 5038 bằng $11\cdot458$. Quầy thứ nhất hẳn sẽ mến thành phố này.

*Nguồn: Platon, "Laws", quyển 5, 737e đến 738b, và quyển 6, 771c, bản dịch của R. G. Bury, Perseus Digital Library.*

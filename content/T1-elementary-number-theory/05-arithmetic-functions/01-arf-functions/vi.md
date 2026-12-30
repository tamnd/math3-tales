---
title: Vị khách số 360
form: 2
quote: "Người ta dặn tôi mang theo mọi thứ chia hết được tôi, nên tôi để thằng em ở nhà."
by: "Số 360, trong phòng đợi"
---

Số 1 đã ngồi trong phòng đợi lâu hơn bất cứ ai, vì hễ có người bước vào là lại tưởng đó là cái giá treo mũ. Đội ba chiếc mũ và một cái ô ướt, số 1 vẫn ngồi im thin thít, chiếc va li bé tí đặt trên đầu gối. Dọc hai bên tường còn nhiều con số khác, con thì béo, con thì gầy, và con nào cũng có một chiếc va li. Trên cửa treo tấm biển: PHÒNG HỒ SƠ ƯỚC SỐ. XIN NÓI THẦM.

Alice và Oliver vốn không định vào phòng hồ sơ nào cả. Hai bạn gặp số 360 trên con đường qua xứ Đồi Chuông, đúng lúc vị khách ấy dừng lại lần thứ tư để xoa bàn tay đau, thế là hai bạn xách giúp va li lên tận cửa. Bây giờ cả hai muốn biết trong đó có gì mà nặng đến thế.

Một bà đi dép nỉ từ hành lang bước ra, không gây một tiếng động. Đó là bà trưởng phòng. Bà thì thầm giải thích rằng ở đây chẳng ai phải khai tên, vì mỗi con số đã là tên của chính mình. Sau lưng bà có sáu quầy. Mỗi quầy chỉ có một câu hỏi, và khách nào đến cũng được hỏi đúng câu ấy.

"Hỏi xong thì người ta làm gì với câu trả lời ạ?" Alice thì thầm.

"Ghi lại," bà trưởng phòng thì thầm đáp. "Mỗi khách, mỗi quầy, một câu trả lời. Đến chiều là hiểu tính nhau cả."

## Một câu hỏi cho mọi con số

![Hình 1. Sáu quầy, mỗi quầy một câu hỏi. Dưới câu hỏi là ký hiệu mà các nhà toán học dùng cho đáp số.](figs/01-vi.svg)

Quầy thứ nhất hỏi: quý khách có bao nhiêu ước? **Ước** của một số là số chia hết được số ấy, không còn dư. Các ước của 12 là 1, 2, 3, 4, 6 và 12, nên vị khách 12 trả lời "sáu", người thư ký ghi số 6, rồi khách kế tiếp bước lên. Số 1 trả lời "một", số 5 trả lời "hai", và cứ thế mãi, vì hàng người đợi của các con số không có điểm cuối.

Những câu hỏi kiểu này có tên chung. **Hàm số học** là một quy tắc cho ứng với mỗi số 1, 2, 3, ... một đáp số, và đáp số ấy cũng là một con số. Đáp số của quầy thứ nhất cho số $n$ được viết là $\tau(n)$, với chữ tau của Hy Lạp. Vậy là $\tau(12)=6$.

Oliver nhìn quanh tường tìm công thức mà không thấy. Cậu nghĩ hàm mà thiếu công thức thì cũng như bánh mà thiếu cách làm. Nhưng cái quầy có hứa hẹn công thức bao giờ đâu. Quầy chỉ hứa rằng ai đến cũng có đáp số, mỗi người một đáp số, hỏi lại bao nhiêu lần vẫn thế. Với một hàm, chừng ấy là đủ.

## Trong va li có gì?

Đến lượt số 360. Oliver xung phong giúp. Cậu chia 360 cho 1, cho 2, cho 3, phép nào hết thì ghi lại, và chợt thấy mình sẽ phải làm thế cho đến tận 360. Cậu đang ở số 17 thì Alice mở chiếc va li.

Mỗi số là một tích các số nguyên tố, và chỉ có một cách phân tích số ấy ra thừa số nguyên tố. Va li của một số đựng đúng những thừa số đó, mỗi thừa số khắc trên một khối gỗ riêng, số nào xuất hiện mấy lần thì có bấy nhiêu khối. Trong va li của 360 có sáu khối: 2, 2, 2, 3, 3 và 5. Hèn gì mà nặng.

Cô bé thử ý của mình với một số nhỏ hơn đã. Số 12 vui lòng cho mượn va li, bên trong có các khối 2, 2 và 3. Lấy một ước bất kỳ của 12, chẳng hạn 4. Khi đó $12=4\cdot3$. Gộp các thừa số nguyên tố của 4 với các thừa số nguyên tố của 3 thì phải được đúng những khối của 12, vì 12 chỉ có một cách phân tích. Như vậy một ước không thể mang khối lạ từ ngoài vào. Ước là một chiếc túi nhỏ, xếp bằng những khối lấy trong va li. Ngược lại, túi nào xếp được cũng là một ước, vì những khối để lại chính là thừa số còn lại của phép nhân.

![Hình 2. Tất cả những chiếc túi xếp được từ va li của 12. Sang phải một ô là thêm một khối 2, xuống dưới là thêm khối 3. Số to trong mỗi túi là tích của các khối.](figs/02-vi.svg)

Có bao nhiêu túi? Số 2 thì có thể không lấy khối nào, lấy một khối hoặc lấy hai khối, tức là ba cách chọn. Số 3 thì để lại hoặc mang đi, hai cách chọn. Mỗi cách chọn này ghép được với mỗi cách chọn kia, nên có $3\cdot2=6$ túi. Chiếc túi rỗng là ước 1. Trông thì như bỏ quên, nhưng 1 chia hết mọi số, và túi rỗng thì va li nào cũng xếp được.

Có một chỗ dễ nhầm. Hai khối 2 giống hệt nhau, nên lấy khối nào trong hai khối thì chiếc túi vẫn thế. Ai xét từng khối một, mang đi hay để lại, sẽ đếm ra $2\cdot2\cdot2=8$ túi cho số 12, trong đó có hai túi bị đếm hai lần. Điều đáng kể là mỗi loại lấy mấy khối.

Với 360, có bốn cách chọn cho số 2, ba cách cho số 3 và hai cách cho số 5:

$$\tau(360)=4\cdot3\cdot2=24$$

Oliver vẫn đang ở số 17. Cậu đặt bút chì xuống, rất đàng hoàng, và bảo rằng cậu cũng vừa định nói thế.

## Vị khách đứng sau

Ngay sau 360 là số 361. Đến đây Oliver thấy mình đã thạo việc. Số lớn hơn thì chứa được nhiều hơn, vậy ắt phải có nhiều ước hơn. Cậu đem chiếc bánh mì kẹp ra đánh cuộc.

Số 361 mở va li. Bên trong chỉ có hai khối: 19 và 19. Thế là được ba túi: túi rỗng, túi một khối, túi hai khối. Đáp số là 3, và Alice ăn chiếc bánh mì kẹp.

![Hình 3. Số ước của từng số từ 349 đến 371. Hai cột màu cam là của 360 và 361.](figs/03-vi.svg)

| Vị khách | Các khối trong va li | Số cách chọn | Số ước |
|---:|---|---|---:|
| 358 | 2, 179 | $2\cdot2$ | 4 |
| 359 | 359 | $2$ | 2 |
| 360 | 2, 2, 2, 3, 3, 5 | $4\cdot3\cdot2$ | 24 |
| 361 | 19, 19 | $3$ | 3 |
| 364 | 2, 2, 7, 13 | $3\cdot2\cdot2$ | 12 |

Dãy cột này chẳng theo thứ tự nào. Trước 360 chưa có số nào đạt tới 24 ước, thế mà ngay sát bên trái, 359 là số nguyên tố và chỉ có 2 ước. Số to hay nhỏ không quyết định được mình có bao nhiêu ước. Quyết định là trong va li có những loại khối nào, mỗi loại mấy khối. Nhiều khối nhỏ thì nhiều cách chọn. Hai khối nặng thì hầu như chẳng có gì mà chọn.

::: {.verse}
**Trong phòng đợi**

| Ba trăm sáu chục thở than:
|     "Sáu viên gạch gỗ chật tràn va li."
| Khách sau hơn một, cười khì:
|     "Có hai khối nặng, việc gì phải lo!"
| "Tôi hăm bốn ước," khoe to,
|     "Anh thì được mấy mà so với người?"
| Khách kia chỉ mỉm môi cười:
|     "Hễ ai chia chác là mời anh ra,
| Chia bàn, chia ghế, chia quà,
|     Còn tôi cứ ngủ tới già vẫn yên."
:::

Đáp số ấy dùng vào việc gì? Giả sử phải xếp 360 chiếc ghế thành các hàng bằng nhau. Mỗi ước là một độ dài của hàng ghế, và có 24 cách xếp. Với 361 chiếc ghế thì chỉ có ba cách: một hàng ngang dài, một hàng dọc dài, hoặc một hình vuông 19 nhân 19. Ai muốn hàng dài khác đi thì phải đi mượn thêm ghế, hoặc giấu bớt ghế.

## Tổng các ước và những số lạ

Quầy thứ hai bảo khách cộng các ước lại. Tổng ấy ký hiệu là $\sigma$, chữ sigma của Hy Lạp, nên $\sigma(12)=1+2+3+4+6+12=28$. Người thư ký ở đây chỉ quan tâm đến cân nặng, và trên bàn có đặt một chiếc cân.

Quầy thứ ba hỏi một chuyện khác: quý khách có bao nhiêu số lạ? Hai số **lạ nhau** khi hai va li không có số nguyên tố nào chung. Sách vở gọi đó là hai số **nguyên tố cùng nhau**. Vị khách 12 bước vào giữa một vòng 12 ngọn đèn, đánh số từ 1 đến 12. Đèn của số nào lạ với 12 thì bật sáng, và người thư ký đếm những ngọn đèn sáng.

![Hình 4. Bên trái, các ước của 12 đặt nối đuôi nhau. Bên phải, những ngọn đèn từ 1 đến 12. Đèn của các số lạ với 12 thì sáng.](figs/04-vi.svg)

Các đèn 1, 5, 7 và 11 sáng, vậy $\varphi(12)=4$. Ký hiệu này là chữ phi của Hy Lạp. Trong vòng đèn của 12, trừ đèn 1 ra, những đèn sáng đều là số nguyên tố, nên người ta dễ tưởng "nguyên tố cùng nhau" chỉ là cách nói trang trọng của "nguyên tố". Không phải vậy. 8 và 9 là hai số lạ nhau, vì một bên chỉ có số 2, bên kia chỉ có số 3, mà cả hai đều không phải số nguyên tố. Là số nguyên tố thì một mình cũng được. Muốn lạ nhau thì phải có hai người. Riêng số 1, với chiếc va li rỗng, lạ với tất cả mọi số. Có lẽ vì thế mà bị tưởng nhầm là giá treo mũ.

## Hai cái chuông và ba con dấu

Quầy thứ tư có hai cái chuông. Chuông nhỏ reo một tiếng cho mỗi *loại* số nguyên tố trong va li, chuông lớn reo một tiếng cho mỗi *khối*. Với 360, chuông nhỏ reo 3 tiếng, chuông lớn reo 6 tiếng. Viết bằng ký hiệu là $\omega(360)=3$ và $\Omega(360)=6$, tức chữ omega thường và chữ omega hoa. Hai chuông reo số tiếng bằng nhau khi và chỉ khi không có khối nào lặp lại. Số như thế gọi là số **không chứa thừa số chính phương**, vì nếu có hai khối $p$ và $p$ giống nhau thì số chính phương $p^2$ là một ước.

![Hình 5. Bốn chiếc va li. Khi hai chuông reo bằng nhau, con dấu là cộng hoặc trừ. Khi hai chuông reo khác nhau, con dấu là không gì cả.](figs/05-vi.svg)

Cô thư ký ở quầy thứ năm có ba con dấu: cộng, trừ và không gì cả. Cô ngó vào va li. Nếu có hai khối giống nhau, cô cầm con dấu thứ ba, và đáp số là $0$. Nếu các khối đều khác nhau, cô đếm chúng. Số khối chẵn thì đóng dấu cộng, tức là $1$, số khối lẻ thì đóng dấu trừ, tức là $-1$. Va li rỗng có 0 khối, mà 0 là số chẵn, nên $\mu(1)=1$. Ký hiệu này là chữ mu của Hy Lạp.

Oliver nhìn 360 nhận con số $0$ và đoán rằng cô thư ký ngủ gật. Nhưng $0$ vẫn là một đáp số, cũng như "không ai cả" vẫn là câu trả lời khi có người hỏi ai đã ăn hết nồi súp. Ba con dấu này rốt cuộc dùng để làm gì thì bà trưởng phòng chưa chịu nói. Bà chỉ bảo rằng sẽ có hôm ai đó bớt đi quá tay, và khi ấy họ sẽ mừng vì có chúng. Buổi chiều, vẫn cô thư ký ấy dùng một quy tắc khác, ký hiệu là $\lambda$, chữ lambda của Hy Lạp. Lúc này khối giống nhau không làm cô bận tâm nữa: cô đếm tất cả các khối, chẵn thì cộng, lẻ thì trừ. Vì vậy số 12, với ba khối, buổi sáng nhận $\mu(12)=0$, còn sau bữa trưa nhận $\lambda(12)=-1$.

Người thư ký cuối cùng là khó tính nhất. Ông chỉ chịu nghe khi trong va li có đúng một loại số nguyên tố. Va li đựng 2, 2, 2 thì được, va li có cả 2 lẫn 3 thì nhận $0$. Có điều với số 8, ông không ghi số 2. Ông ghi lôgarit của 2. Lôgarit là một thước đo biến phép nhân thành phép cộng: vì $12=2\cdot2\cdot3$ nên $\log12=\log2+\log2+\log3$. Với ký hiệu $\Lambda$, chữ lambda hoa, ba ước 2, 4 và 3 của 12 lần lượt góp $\log2$, $\log2$ và $\log3$, ba ước kia góp $0$. Cộng lại được đúng $\log12$. Ông thư ký mỗi lần chỉ nghe được một loại số nguyên tố, vậy mà rốt cuộc đã nghe trọn cả con số.

## Một trang sổ của phòng hồ sơ

Alice xin đáp số của mười hai vị khách đầu tiên và xếp chúng cạnh nhau.

![Hình 6. Đáp số của năm quầy cho các số từ 1 đến 12. Trong mỗi hàng, xanh càng đậm thì đáp số càng lớn. Ở hàng cuối, xanh là cộng, cam là trừ, xám là 0. Khung xanh lá đánh dấu các số nguyên tố.](figs/06-vi.svg)

Đừng học thuộc bảng này. Hãy nhìn các khung xanh lá. Khung nào cũng kể cùng một chuyện: 2 ước, tổng các ước hơn chính số ấy một đơn vị, số các số lạ kém chính số ấy một đơn vị, chuông nhỏ reo một tiếng, và một dấu trừ. Số nguyên tố $p$ chỉ có một khối, nên chỉ xếp được hai túi, $1$ và $p$. Mọi số đứng trước đều lạ với $p$, vì chẳng số nào chứa nổi $p$. Còn ở giữa các khung thì màu sắc nhảy lung tung.

Cuối hành lang có ba ô cửa nhỏ, chẳng ai đứng đợi. Ô thứ nhất trả lời $1$ cho mọi vị khách. Ô thứ hai trả cho mỗi số chính số ấy. Ô thứ ba trả lời $1$ cho vị khách 1, còn ai khác đến cũng nhận $0$. Ba hàm này viết là $1$, $\mathrm{id}$ và $\varepsilon$. Oliver cho rằng cả ba nên được về nghỉ. Bà trưởng phòng hoảng đến mức suýt nói thành tiếng. Đâu có ai đuổi số 0 về nhà chỉ vì cộng thêm 0 thì chẳng được gì, bà thì thầm, và cũng chẳng ai làm được một chiếc máy cộng mà thiếu số 0.

| Quầy | Người thư ký nhìn vào đâu | 12 | 360 |
|---|---|---:|---:|
| 1. $\tau$ | những chiếc túi xếp được | 6 | 24 |
| 2. $\sigma$ | tổng của mọi chiếc túi | 28 | 1170 |
| 3. $\varphi$ | đèn của các số lạ | 4 | 96 |
| 4. $\omega$ và $\Omega$ | số loại, số khối | 2 và 3 | 3 và 6 |
| 5. $\mu$ và $\lambda$ | cộng, trừ hay không gì cả | $0$ và $-1$ | $0$ và $1$ |
| 6. $\Lambda$ | chỉ một loại số nguyên tố | 0 | 0 |

## Con đường đã đi

![Hình 7. Một vòng qua phòng hồ sơ.](figs/07-vi.svg)

Phòng đợi vắng dần. Số 360 xếp các khối gỗ vào va li lần cuối rồi bước ra ngoài trời chiều. Ai đó đã ghim lên chiếc giá treo mũ một tờ giấy:

::: {.verse}
**Nội quy phòng đợi**

| Xin mang cho đầy đủ
| Số nguyên tố trong nhà.
| Có anh em giống hệt
| Cũng cứ dắt theo ra.
|
| Chọn vài viên bỏ túi,
| Viên còn lại để dành.
| Một túi là một ước,
| Túi rỗng cũng rành rành.
|
| Số to đừng vội vã
| Khoe lắm ước hơn người.
| Va li hai khối nặng
| Chỉ ba túi, buồn cười!
|
| Ra về, tìm giá mũ,
| Xin chớ lấy nhầm đi:
| Vị khách tên số Một
| Đang ôm chiếc va li.
:::

Hôm ấy 360 đã sáu lần mở va li, sáu lần xếp mọi thứ trở vào. Oliver, bàn tay vẫn còn đau vì xách hộ, thấy sắp đặt như thế thật là dở. Va li của 8 thì nhẹ, của 9 và của 5 cũng nhẹ, mà $8\cdot9\cdot5=360$. Có nhất thiết phải hỏi cả con số không? Hay có thể gửi ba chiếc va li nhẹ tới ba người thư ký cùng một lúc, rồi cuối cùng ghép các đáp số lại?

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
>
> **Ba ô cửa nhỏ:** $1(n)=1$, $\mathrm{id}(n)=n$, còn $\varepsilon(1)=1$ và $\varepsilon(n)=0$ khi $n>1$.

Cách đọc: $p_1^{a_1}$ cho biết số nguyên tố $p_1$ nằm trong va li $a_1$ lần. Chữ $r$ là số loại. Vạch đứng trong $d\mid n$ đọc là "$d$ chia hết $n$", và $\sum_{d\mid n}$ nghĩa là "cộng theo mọi ước $d$ của $n$". Số $+1$ trong $a_1+1$ là cách chọn không lấy khối nào. Lũy thừa $(-1)^r$ bằng $1$ khi $r$ chẵn và bằng $-1$ khi $r$ lẻ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hàm số học | Một quầy với một câu hỏi | Cho mỗi số một đáp số |
| Ước | Một túi nhỏ xếp từ va li | Đếm mà không phải thử từng số |
| $\sigma$ | Các túi đặt lên cân | So một số với các ước của mình |
| Nguyên tố cùng nhau | Hai va li không có khối chung | Đếm các số lạ, tức $\varphi$ |
| $\omega$ và $\Omega$ | Chuông nhỏ và chuông lớn | Tìm số có khối lặp lại |
| $\mu$ | Ba con dấu | Sửa những chỗ bị đếm hai lần |

## Thử nghĩ xem

1. Va li của số 175 đựng 5, 5, 7. Những đáp số nào của 175 giống của 12, và vì sao? Hãy nêu một quầy mà hai số nhận đáp số khác nhau.
2. Oliver muốn gặp một vị khách có đúng 2 ước, một vị có 3 ước và một vị có 1 ước. Va li của họ trông thế nào?
3. Phần lớn các số có số ước là số chẵn, vì các ước đi thành cặp: 3 đi với 4 trong $12=3\cdot4$. Những số nào có số ước là số lẻ?

::: {.answers}
**Lời giải.** 1. Cả hai đều có một loại xuất hiện hai lần và một loại xuất hiện một lần. Vì thế số ước đều là 6, hai chuông đều reo 2 và 3 tiếng, hai con dấu đều cho $0$ và $-1$. Mấy người thư ký này nhìn vào cách các khối lặp lại, không để ý đó là số nguyên tố nào. Tổng các ước thì khác: 248 với 175 và 28 với 12. 2. Hai ước: chỉ một khối, tức là một số nguyên tố. Ba ước: hai khối giống nhau, như 9 hay 361. Một ước: va li rỗng, và chỉ số 1 mới có. 3. Các số chính phương. Một ước chỉ tự bắt cặp với mình khi đem nhân với chính nó, như 6 trong $36=6\cdot6$, và khi ấy có một ước lẻ ra. Bởi vậy 361 có ba ước.
:::

## Ghi chú lịch sử

**Thành phố 5040 nóc nhà.** Trong tác phẩm *Luật pháp* của triết gia Platon, các nhân vật bàn chuyện lập một thành phố. Thành phố sẽ có 5040 chủ đất, vì con số ấy chia được theo rất nhiều cách. Số ấy chia hết cho mọi số từ 1 đến 10, nên thời chiến thì tiện chia quân, thời bình thì tiện thu thuế và giao kèo. Tất cả có 60 ước. Trong các số đến 12 chỉ có 11 là trục trặc. Chuyện ấy cũng dễ chữa, người nói bảo: bớt đi hai nhà. Quả thật 5038 bằng $11\cdot458$. Quầy thứ nhất hẳn sẽ mến thành phố này.

*Nguồn: Platon, "Laws", quyển 5, 737e đến 738b, và quyển 6, 771c, bản dịch của R. G. Bury, Perseus Digital Library.*

**Góc vuông 100 phần.** Trong thập niên 1790, nước Pháp làm lại các đơn vị đo theo số mười và số một trăm. Góc vuông sẽ có 100 độ, cả vòng tròn 400 độ. Nhà toán học Laplace cho sửa đồng hồ của mình sang giờ thập phân và dùng các đơn vị mới trong bộ sách lớn viết về bầu trời. Hầu như chẳng mấy ai theo ông. Số 360 có 24 ước, còn 400 có 15. Ai phải chia vòng tròn thành ba, sáu, chín hay mười hai phần bằng nhau đều mừng khi trong va li có khối 3, mà 400 thì không có.

*Nguồn: MacTutor History of Mathematics, J. J. O'Connor và E. F. Robertson, "Decimal time and angles".*

---
title: Con số lớn ở giữa
form: 2
quote: "Tầng trên có hai đứa chúng tôi, tầng dưới cũng có hai đứa chúng tôi, thành ra tối nay tôi rảnh."
by: "Một thừa số 7"
---

Có dạo trên xe của bà Tullakarr có hai mươi ngọn đèn mà chỉ còn dầu cho mười ngọn. Vốn làm gì cũng muốn cho đến nơi đến chốn, bà định thử hết mọi cách: mỗi tối thắp một bộ mười ngọn khác nhau trong hai mươi ngọn ấy. Bà kể cho Alice nghe như kể một kế hoạch cũ không thành. Có $184\,756$ cách, tức là hệ số nhị thức $\binom{20}{10}$, nên phải mất 506 năm, mà mới sau tuần đầu hai đầu gối của bà đã phản đối.

Chính con số này làm Alice ngạc nhiên ở cuối truyện trước. Phân tích ra thừa số nguyên tố thì được

$$184\,756=2^2\cdot11\cdot13\cdot17\cdot19,$$

và giữa mốc 10 với mốc 20 có đúng các nhà 11, 13, 17 và 19. Cả bốn nhà đều có trong con số, mỗi nhà một lần. Các nhà 3, 5 và 7 ở gần hơn nhiều thì lại vắng mặt. Nếu đây không phải là chuyện may rủi thì con số này là một bản danh sách nhà mà chẳng ai phải ngồi chép.

## Con số ấy lớn chừng nào?

Trước khi nhờ đến một con số, nên biết số ấy to nhỏ ra sao. Alice viết ra cả hàng có con số ấy: số cách thắp 0 ngọn trong 20 ngọn, 1 ngọn, 2 ngọn, và tiếp tục đến 20 ngọn.

![Hình 1. 21 số của hàng 20. Các số lớn dần cho đến giữa hàng, rồi nhỏ lại y như lúc đầu.](figs/01-vi.svg)

Số ứng với mười ngọn là số lớn nhất. Vì sao? Đang có $k$ ngọn sáng, ta thắp thêm một ngọn. Có $20-k$ ngọn tối để chọn. Nhưng làm thế thì mỗi bộ $k+1$ ngọn được đếm $k+1$ lần, vì ngọn nào trong bộ cũng có thể là ngọn thắp sau cùng. Vậy từ một số của hàng sang số kế tiếp, ta nhân với $20-k$ rồi chia cho $k+1$. Chừng nào số đèn sáng chưa tới một nửa thì phần nhân lớn hơn phần chia. Qua khỏi giữa hàng thì ngược lại.

Còn tổng của cả hàng thì biết ngay, khỏi phải cộng. Mỗi ngọn trong hai mươi ngọn đèn hoặc sáng hoặc tắt, nên chiếc xe có tất cả $2^{20}=4^{10}=1\,048\,576$ dáng vẻ. Vậy số ở giữa nhỏ hơn $4^{10}$. Nhưng số ấy cũng không thể nhỏ hơn quá nhiều. Số đầu và số cuối của hàng đều là 1. Gộp hai số này làm một phần thì 21 số chỉ còn là 20 phần. Phần lớn nhất ít ra cũng phải bằng trung bình cộng, tức là ít nhất $4^{10}/20$, khoảng $52\,429$.

Số 20 ở đây chẳng có gì đặc biệt. Với $2n$ ngọn đèn, lập luận y như thế cho ta

$$\frac{4^n}{2n}\le\binom{2n}n<4^n.$$

| Số đèn $2n$ | Ít nhất | Số ở giữa | Nhỏ hơn |
|---:|---:|---:|---:|
| 6 | 10,7 | 20 | 64 |
| 20 | 52 429 | 184 756 | 1 048 576 |
| 60 | $1{,}9\cdot10^{16}$ | $1{,}18\cdot10^{17}$ | $1{,}2\cdot10^{18}$ |

Hai bên chênh nhau $2n$ lần, nghe thì nhiều, nhưng đặt cạnh $4^n$ thì chỉ là tiền lẻ. Số $4^{30}$ có mười chín chữ số, còn số 60 có hai.

## Tầng trên và tầng dưới

Giờ xem trong con số có những ai. Con số là một phân số,

$$\binom{20}{10}=\frac{1\cdot2\cdot3\cdots20}{(1\cdot2\cdots10)\cdot(1\cdot2\cdots10)},$$

và Alice vẽ thành một tòa lầu hai tầng. Tầng trên là các số từ 1 đến 20. Tầng dưới có hai căn phòng, phòng nào cũng có các số từ 1 đến 10. Hễ một thừa số nguyên tố ở tầng trên gặp đúng thừa số ấy từ tầng dưới đi lên thì cả hai cúi chào nhau rồi cùng biến mất. Người ta gọi thế là giản ước. Thừa số nào không gặp được ai thì ở lại, và tích của những thừa số ở lại chính là con số của chúng ta.

![Hình 2. Phân số vẽ thành tòa lầu hai tầng. Các số nguyên tố màu cam chỉ có ở tầng trên nên ở lại. Thừa số 7 có hai lần ở tầng trên, nhưng phòng nào ở tầng dưới cũng có 7. Số 15 trong vòng nét đứt tách ra thành 3 và 5 mà đi xuống.](figs/02-vi.svg)

Lấy số 13 mà xem. Tầng trên có một thừa số 13, nằm trong chính số 13. Bội tiếp theo là 26, đã quá lớn đối với tòa lầu. Tầng dưới không có 13 nào, vì mỗi phòng chỉ đến số 10. Thế là 13 không gặp ai và ở lại. Với 11, 17 và 19 cũng vậy, và với mọi số nguyên tố $p$ nằm giữa $n$ và $2n$ cũng vậy: tầng trên có $p$, không có $2p$, còn tầng dưới không có bội nào của $p$. Số nguyên tố như thế có mặt trong $\binom{2n}n$ đúng một lần. Bản danh sách kia không phải do may rủi.

Oliver bèn đoán rằng 15 cũng là ước của con số, vì 15 cũng ở giữa 10 và 20 như các số kia. Nhưng $184\,756$ không chia hết cho 15. Cậu đi tìm dọc cầu thang và biết được đầu đuôi: 15 đã tách ra thành 3 và 5, mỗi thừa số đi một ngả, và ngả nào cũng gặp người quen. Chỉ hợp số mới gặp cảnh ấy. Số nguyên tố không tách ra được, nên muốn giản ước thì phải gặp đúng chính mình.

## Thừa số 7 gặp chính mình

Có một nhà mà Alice mong nhất, đó là nhà 7. Số 7 là số nguyên tố, lại ở gần, lại có mặt ở tầng trên hai lần, trong 7 và trong 14. Cô đợi mãi mà chẳng thấy ai ra.

::: {.verse}
**Bốn chú 7**

| Gác trên, đôi 7 sửa sang,
| Chải đầu, cài cúc, rộn ràng chờ ăn.
| Dưới kia, đôi 7 băn khoăn,
| Đánh đôi giày mới, sửa khăn ra ngoài.
|
| Hai đôi gặp giữa thang dài,
| Cúi chào một cái, chẳng ai trở về.
| Mười ba một bát cháo kê:
| "May thay tầng dưới chẳng hề có tôi."
:::

Tầng trên hai, mỗi phòng ở tầng dưới một: $2-1-1=0$. Mọi số nguyên tố $p$ mà $p$ và $2p$ còn vừa trong $2n$, nhưng $3p$ thì không, đều chịu chung số phận. Nếu $3p$ lớn hơn $2n$ thì $p$ lớn hơn $\frac23n$. Vậy đó là các số nguyên tố giữa $\frac23n$ và $n$. Hình dung con đường đến mốc $2n$ thì đây là đoạn từ một phần ba đường đến giữa đường. Với $n\ge3$, không số nguyên tố nào ở đoạn này có trong $\binom{2n}n$. (Với $n=2$ thì hơi trục trặc, vì số 4 ở tầng trên mang tới hai thừa số 2, và $\binom42=6$ còn giữ lại một.)

Vậy có những nhà chắc chắn ở trong con số, và có những nhà chắc chắn không ở trong đó. Điều thứ hai nghe như chuyện vặt. Nhưng qua một truyện nữa, cả một chứng minh sẽ dựa vào điều ấy.

## Mỗi hàng để lại 0 hoặc 1

Thế còn các số nguyên tố nhỏ? Chúng đến cùng các lũy thừa. Ở truyện về cái cổng, ta đếm các thừa số 2 của một giai thừa theo hàng: các bội của 2, rồi các bội của 4, của 8, và tiếp tục như thế. Bây giờ ta đếm như vậy ở cả hai tầng.

| Số nguyên tố | Tầng trên, đến 20 | Tầng dưới, hai lần đến 10 | Còn lại |
|---:|---|---|---:|
| 2 | 10 + 5 + 2 + 1 | 10 + 4 + 2 + 0 | 2 |
| 3 | 6 + 2 | 6 + 2 | 0 |
| 5 | 4 | 4 | 0 |
| 7 | 2 | 2 | 0 |
| 11 | 1 | 0 | 1 |

Đọc dòng của số 2, từng số hạng một: $10-10=0$, rồi $5-4=1$, rồi $2-2=0$, rồi $1-0=1$. Lần nào hiệu cũng là 0 hoặc 1, không bao giờ hơn. Lý do rất đơn giản. Gọi $m$ là 2, 4, 8 hay bất cứ số nào khác, và đếm các bội của $m$ đến $n$. Giả sử có $q$ bội, và cuối đường còn thừa một mẩu ngắn hơn $m$. Đặt hai con đường như thế nối đuôi nhau thì được con đường đến $2n$. Trên đó có $2q$ khúc trọn vẹn và hai mẩu thừa. Hai mẩu cùng ngắn hơn $m$ thì ghép lại may ra được thêm một khúc dài $m$, chứ không thể được hai.

![Hình 3. Hai con đường đến n nối đuôi nhau, chia thành khúc dài m. Hai mẩu thừa ghép lại nhiều nhất được thêm một khúc, không thể được hai.](figs/03-vi.svg)

Vậy mỗi hàng góp nhiều nhất một thừa số $p$. Có bao nhiêu hàng? Chỉ những lũy thừa $p,p^2,p^3,\dots$ không vượt quá $2n$ mới có bội trong tòa lầu. Nếu lũy thừa cuối cùng như thế là $p^r$ thì có $r$ hàng, và $p$ có mặt nhiều nhất $r$ lần. Nghĩa là:

$$\text{nếu }p^k\text{ là ước của }\binom{2n}n\text{ thì }p^k\le2n.$$

Số $\binom{60}{30}$ có mười tám chữ số, còn $2^{50}$ có mười sáu, nên nếu chỉ xét độ lớn thì vẫn thừa chỗ cho một lũy thừa như thế. Thế mà trong đó chỉ có $2^4=16$, và chưa cần nhìn ta đã biết không thể có quá $2^5=32$. Không số nguyên tố nào mang được một lũy thừa lớn vào con số này.

Từ đây suy ra thêm một điều. Nếu $p$ lớn hơn $\sqrt{2n}$ thì ngay $p^2$ đã quá lớn, và chỉ còn một hàng. Số nguyên tố như thế có mặt một lần hoặc không có mặt.

## Bản đồ ai có mặt

Giờ thì mọi nhà đến mốc $2n$ đều có chỗ trên cùng một bản đồ. Alice vẽ cho $n=30$.

![Hình 4. Tất cả các số nguyên tố đến 60, và chỗ của chúng trong số cách chọn 30 trong 60 ngọn đèn. Số ghi trong đèn sáng là số lần có mặt. Đèn tắt là không có mặt. Hai mảng tô nền là đoạn từ 20 đến 30 và nửa sau con đường.](figs/04-vi.svg)

Con số ấy là $\binom{60}{30}=118\,264\,581\,564\,861\,424$. Chẳng ai phải thử ước nào mới tìm ra các thừa số nguyên tố. Ở nửa sau con đường, từ 31 đến 59, nhà nào cũng có mặt một lần. Giữa 20 và 30 có hai nhà 23 và 29, cả hai đều vắng. Ở một phần ba đầu, số nguyên tố nào trên $\sqrt{60}\approx7{,}7$ thì có mặt một lần hoặc vắng, và nhìn vào hàng duy nhất của số ấy là biết. Với 2, 3, 5 và 7, lũy thừa nhiều nhất là 60.

![Hình 5. Bốn khúc của con đường đến 2n. Vạch đứt nằm ở căn bậc hai của 2n.](figs/05-vi.svg)

Điều Alice thích nhất là hai nửa công việc tách hẳn nhau. Cô tìm ra độ lớn mà không cần đến số nguyên tố nào, và tìm ra các thừa số nguyên tố mà không cần tính con số ra. Vậy có thể đem hai kết quả ra so, biết đâu lại được điều gì mới.

## Con đường đã đi

![Hình 6. Một con số, nhìn từ hai phía.](figs/06-vi.svg)

Bà Tullakarr thắp mười ngọn trong hai mươi ngọn đèn, vẫn mười ngọn như mọi khi, còn Oliver đọc to mấy dòng cậu vừa viết lên thành xe:

::: {.verse}
**Ai có mặt**

| Con số giữa to tròn,
| Chứa nhiều nhà, chẳng hết.
| Nửa sau, tìm khỏi mệt:
| Nhà nào cũng vẫn còn.
|
| Từ một phần ba lên
| Đến giữa: không ai cả.
| Hai với hai, thong thả
| Cúi chào là mất tên.
|
| Số nhỏ gánh trên vai
| Lũy thừa, nhưng có cỡ:
| Quá hai n là vỡ,
| Luật ấy chẳng trừ ai.
|
| Còn to nhỏ chừng nào?
| Dưới bốn mũ n đấy.
| Chia hai n thì thấy
| Số ta lại trên cao.
:::

Giáo sư ngắm chiếc xe một lúc. Số ở giữa không thể nhỏ hơn tích của mọi nhà ở nửa sau con đường, ông nói, vì các nhà ấy đều nằm trong đó. Mà số ấy lại nhỏ hơn $4^n$. Dưới một cái nắp như thế thì nhét được bao nhiêu nhà?

## Bí mật toán học

> Với $n\ge1$, đặt $\displaystyle N=\binom{2n}n=\frac{(2n)!}{n!\,n!}$. Khi đó $\dfrac{4^n}{2n}\le N<4^n$.
>
> Với số nguyên tố $p$: $\ v_p(N)=\displaystyle\sum_{p^k\le2n}\Bigl(\Bigl\lfloor\frac{2n}{p^k}\Bigr\rfloor-2\Bigl\lfloor\frac n{p^k}\Bigr\rfloor\Bigr)$, và mỗi dấu ngoặc bằng 0 hoặc 1.
>
> **1.** Nếu $p^k$ là ước của $N$ thì $p^k\le2n$.
>
> **2.** Nếu $p>\sqrt{2n}$ thì $p$ có mặt trong $N$ nhiều nhất một lần.
>
> **3.** Nếu $n<p\le2n$ thì $p$ có mặt trong $N$ đúng một lần.
>
> **4.** Nếu $n\ge3$ và $\frac23n<p\le n$ thì $p$ không là ước của $N$.

Cách đọc các ký hiệu: $v_p(N)$ là số mũ của số nguyên tố $p$ trong $N$, còn $\lfloor x\rfloor$ là phần nguyên của $x$. Tổng trên là công thức Legendre ở truyện 10.2, viết một lần cho tầng trên và hai lần cho hai phòng ở tầng dưới. Số $N$ gọi là hệ số nhị thức ở giữa hàng $2n$.

Ở dòng thứ tư, vì sao chỉ có một hàng? Nếu $p>\frac23n$ và $n\ge3$ thì $p$ lớn hơn 2, nên $p\ge3$. Do đó $p^2\ge3p>2n$, và hàng của $p^2$ trống trơn. Điều kiện $n\ge3$ được dùng chính ở đây. Với $n=2$ và $p=2$ thì bình phương là 4, vẫn còn vừa trong $2n=4$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\binom{2n}n$ lớn nhất trong hàng | Chiếc xe thắp một nửa số đèn | Biết độ lớn mà không cần tính ra |
| Số nguyên tố giữa $n$ và $2n$ | Số 13 không có ai ở tầng dưới để gặp | Số nào cũng có mặt, đúng một lần |
| Số nguyên tố giữa $\frac23n$ và $n$ | Bốn chú 7 trên cầu thang | Không số nào có mặt |
| Mỗi hàng 0 hoặc 1 | Hai mẩu thừa ghép được nhiều nhất một khúc | Lũy thừa nguyên tố không vượt quá $2n$ |
| Số nguyên tố, không phải hợp số | Số 15 tách thành 3 và 5 mà đi | Chỉ số nguyên tố mới qua được cầu thang |

## Thử nghĩ xem

1. Theo dòng thứ tư trong khung, những số nguyên tố nào chắc chắn không là ước của $\binom{100}{50}$?
2. Lũy thừa của 3 trong $\binom{100}{50}$ lớn nhất có thể là bao nhiêu?
3. Vì sao với số nguyên tố 13 trong Hình 4, phải nhìn vào hàng của 13 thì mới biết chắc?

::: {.answers}
**Lời giải.** 1. Các số nguyên tố giữa $33{,}3$ và 50, tức là 37, 41, 43 và 47. 2. Các lũy thừa đến 100 là 3, 9, 27 và 81, nên nhiều nhất là $3^4=81$. Con số này đúng là có lũy thừa ấy. 3. Số 13 lớn hơn $\sqrt{60}$ nên có mặt nhiều nhất một lần, nhưng lại nhỏ hơn $\frac23\cdot30=20$, nên cả dòng thứ ba lẫn dòng thứ tư đều không dùng được. Hàng của 13 cho $4-2\cdot2=0$, vậy 13 vắng mặt. Với 11 thì hàng cho $5-4=1$.
:::

## Ghi chú lịch sử

**Một bảng có sáu hàng.** Những hàng số này lâu đời hơn mọi ngọn đèn trên con đường này. Nhà toán học Trung Quốc Giả Hiến (Jia Xian), sống ở thế kỷ mười một, đã có một bảng đến hàng 1, 6, 15, 20, 15, 6, 1, và nói rõ cách lập: cộng hai số ở phía trên. Ta biết điều đó vì Dương Huy (Yang Hui) đã chép lại trong một cuốn sách năm 1261, và ghi rõ mình học của ai. Số lớn nhất của hàng cuối ấy là 20, đúng là số ở giữa đầu tiên trong bảng của chúng ta.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Jia Xian" và "Yang Hui", MacTutor.*

**Con số nào không có ai trùng?** Paul Erdős hỏi: có khi nào số ở giữa $\binom{2n}n$ là tích của những số nguyên tố đôi một khác nhau không? Với $n=1$, $2$ và $4$ thì có, đó là $2$, $6$ và $70$. Ông đoán rằng từ $n=5$ trở đi thì không bao giờ có nữa. András Sárközy chứng minh điều này năm 1985 cho mọi $n$ đủ lớn, rồi năm 1996 Andrew Granville và Olivier Ramaré chứng minh cho tất cả những $n$ còn lại. Vậy số ở giữa nào về sau cũng có một số nguyên tố đến ít nhất hai lần, tuy theo khung ở trên, chỉ những số nguyên tố không quá $\sqrt{2n}$ mới làm được việc ấy.

*Nguồn: T. F. Bloom, "Problem 175", erdosproblems.com, và E. W. Weisstein, "Erdős Squarefree Conjecture", MathWorld.*

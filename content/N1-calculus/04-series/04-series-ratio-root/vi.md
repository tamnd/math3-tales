---
title: Món sau là một phần của món trước
form: 2
quote: "Ngày thứ ba mươi, tôi được trả một phần tỉ đồng. Tôi đem đóng khung rồi."
by: "Một trong ba mươi bác thợ hôm ấy"
---

Ngày đầu có một bác thợ đến, ngày thứ hai có hai, ngày thứ ba có ba, và đến ngày thứ tư thì bác Dolsemm thôi không học tên họ nữa. Nước sông dâng lên, xô vào cây cầu của bác, nên mỗi ngày bác cần thêm một người giúp. Nhưng bác cũng muốn tiền công đừng nhiều. Vì thế, ngày thứ $n$ có $n$ thợ, và mỗi người được trả $\frac1{2^n}$ đồng, tức là một đồng chia đôi $n$ lần.

Người thợ đầu tiên được $\frac12$ đồng. Hôm sau hai người, mỗi người một phần tư, cộng lại cũng là $\frac12$. Hôm sau nữa là ba phần tám. Các bác thợ đếm tiền công, rồi đếm lại xem mình có mấy người. Cô bé Alice giữ hộp tiền, còn cậu Oliver nhìn ra đường, thấy thợ kéo đến càng lúc càng đông.

![Hình 1. Tiền công từng ngày. Mỗi ô nhỏ là công của một người thợ.](figs/01-vi.svg)

Ngày nào cũng phải trả cho đông người hơn hôm trước, mà không có ngày cuối cùng, thì hóa đơn có tổng được không?

## Công giảm một nửa, người thêm một

"Người càng ngày càng đông thì tiền mấy cho đủ," Oliver nói. Alice nhìn vào hộp tiền: mấy ngày đầu vơi nhiều, về sau vơi ít. Cô đặt một câu hỏi mới. Cô không hỏi mỗi ngày tốn bao nhiêu. Cô hỏi ngày này bằng mấy phần ngày hôm trước.

| Ngày | Số thợ | Công mỗi người | Cả ngày tốn | Bằng mấy phần hôm trước, khoảng |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1/2 | 0,5 | |
| 2 | 2 | 1/4 | 0,5 | 1,000 |
| 3 | 3 | 1/8 | 0,375 | 0,750 |
| 4 | 4 | 1/16 | 0,25 | 0,667 |
| 5 | 5 | 1/32 | 0,15625 | 0,625 |

Vì sao cột cuối nhỏ dần? Từ ngày $n$ sang ngày $n+1$, công mỗi người giảm một nửa, còn số thợ tăng từ $n$ lên $n+1$. Vậy tiền cả ngày được nhân với $\frac12\cdot\frac{n+1}n$. Đang có hai người mà thêm một thì là nhiều. Đang có một nghìn người mà thêm một thì gần như không thấy gì. Cho nên số nhân này tiến về $\frac12$.

Số nhân ấy gọi là **tỉ số** của hai khoản liền nhau. Với các khoản $a_1,a_2,a_3,\ldots$ thì tỉ số là $\frac{a_{n+1}}{a_n}$.

## Hóa đơn tự sinh ra hàng xóm

Trong làng, muốn biết một hóa đơn có tổng hay không, người ta đặt tờ ấy cạnh một hóa đơn khác đã biết là có tổng. Loại hóa đơn này thì chẳng nhà nào có. Nhưng hãy nhìn các tỉ số từ ngày $4$ trở đi. Chúng bằng $\frac23$ hoặc nhỏ hơn, và chỉ có giảm. Ngày $3$ tốn $\frac38$. Vậy ngày $4$ tốn không quá $\frac23$ của số ấy, ngày $5$ không quá $\frac23$ của ngày $4$, và tiếp tục như thế. Cả hóa đơn kể từ ngày $3$ không quá

$$\frac38\Bigl(1+\frac23+\frac49+\frac8{27}+\cdots\Bigr)=\frac38\cdot\frac1{1-\frac23}=\frac98 .$$

Trong ngoặc là một chuỗi hình học: số sau bằng số trước nhân với một số cố định, ở đây là $\frac23$. Tổng của chuỗi như vậy thì ta đã biết. Hai ngày đầu tốn cả thảy một đồng. Vậy tổng không quá $2\frac18$ đồng, cho tất cả thợ của tất cả các ngày.

![Hình 2. Tiền công từ ngày 3 trở đi, và ông hàng xóm mỗi ngày giảm đúng một phần ba. Hàng xóm không bao giờ thấp hơn.](figs/02-vi.svg)

Thế là chẳng phải mượn hàng xóm của ai. Hàng xóm mọc ra từ chính tờ hóa đơn. Đó là **tiêu chuẩn tỉ số**. Nếu các tỉ số tiến về một số $q$ nhỏ hơn $1$, hãy chọn một số $r$ nằm giữa $q$ và $1$. Từ một khoản nào đó, mọi tỉ số đều dưới $r$. Kể từ đấy, khoản sau không quá $r$ lần khoản trước, và một chuỗi hình học với số nhân $r$ nằm phía trên hóa đơn. Vậy hóa đơn có tổng.

![Hình 3. Các tỉ số của tiền công tiến về 1/2. Từ chấm thứ ba trở đi chúng không vượt quá 2/3, mà 2/3 thì nhỏ hơn 1.](figs/03-vi.svg)

Nếu các tỉ số tiến về một số lớn hơn $1$ thì từ một khoản nào đó, khoản sau luôn lớn hơn khoản trước. Các khoản như thế không tiến về $0$, nên không có tổng.

## Hóa đơn núi lửa

Một ông thợ làm pháo hoa nghe chuyện, bèn mang hóa đơn của mình đến. Khoản thứ $n$ là $\frac{10^n}{n!}$, trong đó $n!$ là tích $1\cdot2\cdot3\cdots n$. Muốn có khoản sau, lấy khoản trước nhân $10$ rồi chia cho số thứ tự của khoản sau.

| Khoản | Số đồng, khoảng | Bằng mấy lần khoản trước, khoảng |
|---:|---:|---:|
| 1 | 10 | |
| 2 | 50 | 5,000 |
| 5 | 833,3 | 2,000 |
| 9 | 2755,7 | 1,111 |
| 10 | 2755,7 | 1,000 |
| 15 | 764,7 | 0,667 |
| 20 | 41,1 | 0,500 |

Mới năm khoản mà trong đầu Oliver đã bán xong chiếc xe đạp. Nhưng số nhân để sang khoản $n+1$ là $\frac{10}{n+1}$, và số này tiến về $0$. Sau khoản $20$, khoản nào cũng dưới một nửa khoản trước. Vậy tất cả những gì đến sau đó cộng lại còn ít hơn chính khoản $20$, tức là khoảng $41$ đồng. Tổng hơn $22\,000$ đồng một chút. Nhiều tiền thật đấy, nhưng vẫn là một con số.

![Hình 4. Các khoản của hóa đơn pháo hoa. Chúng lên cho đến khoản 9, khoản 10 bằng khoản 9, rồi giảm dần về 0.](figs/04-vi.svg)

::: {.verse}
**Hóa đơn núi lửa**

| Mười đồng, rồi vọt năm mươi,
| Dòng sau trăm mấy, khách ngồi khóc than.
| Khói phun tới đỉnh ngút ngàn:
| Hai nghìn bảy lẻ, còn toàn lửa thôi!
| Thế rồi dòng bớt sục sôi,
| Đến dòng hai chục, nửa rồi nửa thêm.
:::

Vậy mấy tỉ số đầu không đáng kể. Đáng kể là về lâu về dài chúng ra sao.

## Khi tiêu chuẩn im lặng

Bây giờ Oliver nghĩ mình đã nắm được: khoản sau nhỏ hơn khoản trước thì có tổng. Cậu thử với đá xây cầu, các bậc $1,\frac12,\frac13,\ldots$. Tỉ số là $\frac n{n+1}$, lần nào cũng dưới $1$. Vậy mà các bậc ấy cộng lại vượt qua mọi khoảng cách, như chồng đá của bác Dolsemm trên sông đã cho thấy.

Thiếu cái gì? Các tỉ số $\frac12,\frac23,\frac34,\ldots$ bò dần lên $1$. Số nào cũng dưới $1$, nhưng không có một số cố định nào dưới $1$ mà đứng được trên tất cả. Bạn chọn $r=0{,}99$ ư, sau một trăm phiến đá các tỉ số đã vượt qua rồi. Thế nên không có chuỗi hình học nào nằm phía trên hóa đơn này.

![Hình 5. Các tỉ số của đá xây cầu. Chấm nào cũng dưới 1, nhưng vạch nào dưới 1 rồi cũng bị vượt qua.](figs/05-vi.svg)

Tỉ số tiến về $1$ cũng không có nghĩa là không có tổng. Với đá lát sân $\frac1{n^2}$, các tỉ số cũng tiến về $1$, mà hóa đơn ấy có tổng. Ở đây tiêu chuẩn im lặng, và ta phải quay lại đi tìm hàng xóm. Tiêu chuẩn tỉ số chỉ nhận ra những hóa đơn giảm nhanh như chuỗi hình học hoặc nhanh hơn thế.

## Hóa đơn đi khập khiễng

Hóa đơn cuối cùng trong buổi tối là của một ông già đánh xe, người hay viết lộn hai dòng liền nhau: $\frac14,\frac12,\frac1{16},\frac18,\frac1{64},\frac1{32}$ và tiếp tục như thế. Các tỉ số là $2,\frac18,2,\frac18$. Chúng không tiến về số nào.

Alice bèn đòi ít hơn. Cô không cần biết từng số nhân. Cô muốn biết số nhân trung bình. Bắt đầu từ $1$, nhân $n$ lần với cùng một số nào thì ra khoản thứ $n$? Đó là căn bậc $n$ của khoản ấy.

| Thứ tự $n$ | Khoản | Căn bậc $n$, khoảng |
|---:|---:|---:|
| 1 | 1/4 | 0,250 |
| 2 | 1/2 | 0,707 |
| 3 | 1/16 | 0,397 |
| 4 | 1/8 | 0,595 |
| 9 | 1/1024 | 0,463 |
| 10 | 1/512 | 0,536 |

Các căn cũng khập khiễng, nhưng nhẹ dần, và tiến về $\frac12$. Chẳng lạ: khoản thứ $n$ là $\frac12$ nhân với chính mình $n$ lần, rồi gấp đôi hoặc chia đôi thêm một lần. Càng nhiều khoản thì một lần thêm ấy càng ít đáng kể.

![Hình 6. Phía trên, các tỉ số của tờ hóa đơn khập khiễng nhảy giữa 2 và 1/8. Phía dưới, các căn tiến về 1/2.](figs/06-vi.svg)

Nếu các căn tiến về một số nhỏ hơn $1$, ta lại chọn $r$ nằm giữa số đó và $1$. Từ một khoản nào đó, căn nhỏ hơn $r$, tức là khoản thứ $n$ nhỏ hơn $r^n$, và ông hàng xóm hình học đứng ngay đây. Đó là **tiêu chuẩn căn**. Tiêu chuẩn tỉ số dùng được ở đâu thì tiêu chuẩn căn cũng dùng được ở đó, và có khi còn dùng được ở chỗ tiêu chuẩn kia chịu thua. Có điều tỉ số thường dễ tính hơn. Khi căn tiến về $1$ thì tiêu chuẩn này cũng im lặng.

## Khi nào thì được dừng?

Có một số mà máy tính bỏ túi hiện ra là $2{,}718281828\ldots$. Số ấy tên là $e$, và là tổng

$$e=1+1+\frac1{2!}+\frac1{3!}+\frac1{4!}+\cdots .$$

Máy tính đâu có thời gian vô tận. Máy phải dừng, và phải biết mình đã bỏ lại bao nhiêu. Ở đây khoản sau cũng là một phần của khoản trước: lần lượt chia cho $2$, $3$, $4$, $5$. Nếu dừng ngay trước $\frac1{10!}$ thì các tỉ số tiếp theo không quá $\frac1{11}$. Vậy phần còn lại không quá $\frac1{10!}\cdot\frac1{1-\frac1{11}}$, tức là khoảng $0{,}0000003$.

| Số khoản đã cộng | Tổng, khoảng | Phần còn lại không quá, khoảng |
|---:|---:|---:|
| 6 | 2,716666666667 | 0,0016 |
| 8 | 2,718253968254 | 0,000028 |
| 10 | 2,718281525573 | 0,0000003 |
| 14 | 2,718281828447 | 0,000000000012 |

Vậy cùng một ý vừa cho biết có tổng, vừa cho biết tổng đang có trong tay tốt đến đâu. Mười bốn khoản là đủ cho mười chữ số sau dấu phẩy. Người ta tính những số không ai viết ra hết được bằng cách ấy.

## Con đường đã đi

![Hình 7. Hỏi gì một hóa đơn không có hàng xóm.](figs/07-vi.svg)

Tối thứ ba mươi, Alice viết lên nắp hộp tiền:

::: {.verse}
**Bằng mấy phần dòng trước?**

| Hỏi từng khoản nhỏ, khoản to:
| So dòng vừa trước, được cho mấy phần?
| Một phân số chặn xa gần,
| Nhỏ hơn một nhé, khỏi cần hỏi ai.
| Trong tờ giấy đã có ngay
| Ông hàng xóm tốt đứng đây kề mình.
| Nhưng khi tỉ số rập rình
| Tiến về số một: lặng thinh, hỏi hoài!
:::

Nước rút, các bác thợ ra về. Bác Dolsemm treo một cánh cổng ở cuối cầu. Cổng chưa có chốt, ai đẩy một cái là cứ đưa qua đưa lại: ra một mét, vào nửa mét, ra một phần ba mét. Từ đầu đến giờ, hóa đơn nào cũng chỉ có những dòng phải trả. Nếu các dòng cứ một cộng một trừ thì chuyện gì xảy ra?

## Bí mật toán học

> **Tiêu chuẩn tỉ số.** Cho $a_k>0$ và $\dfrac{a_{k+1}}{a_k}\to q$. Nếu $q<1$ thì $\sum a_k$ hội tụ. Nếu $q>1$ thì chuỗi phân kỳ. Nếu $q=1$ thì tiêu chuẩn không cho biết gì.
>
> **Tiêu chuẩn căn.** Cho $a_k\ge0$ và $\sqrt[k]{a_k}\to q$. Nếu $q<1$ thì $\sum a_k$ hội tụ. Nếu $q>1$ thì chuỗi phân kỳ. Nếu $q=1$ thì tiêu chuẩn không cho biết gì.
>
> **Phần dư.** Nếu $\dfrac{a_{k+1}}{a_k}\le r<1$ với mọi $k>n$ thì $a_{n+1}+a_{n+2}+\cdots\le\dfrac{a_{n+1}}{1-r}$.

Ở đây $q$ là giới hạn của các số nhân, còn $r$ là một số cố định có khoảng trống ở cả hai phía: lớn hơn $q$ và nhỏ hơn $1$. Chứng minh cần đến khoảng trống ấy. Nếu chỉ biết từng tỉ số nhỏ hơn $1$ thì bạn chưa có $r$. Khẳng định thứ ba là điều máy tính dùng cho số $e$, với $r=\frac1{n+2}$ khi máy dừng ở $\frac1{n!}$. Với $e$, ta đếm từ $0$, và $0!=1$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tiêu chuẩn tỉ số | Thợ thêm một người, công giảm một nửa | Các khoản có lũy thừa và có $n!$ |
| Số $r$ nhỏ hơn $1$ | Một vạch nằm trên mọi chấm về sau | Làm ra một ông hàng xóm hình học từ chính hóa đơn |
| Trường hợp im lặng | Tỉ số của đá xây cầu bò dần lên $1$ | Ở đó đừng kết luận gì |
| Tiêu chuẩn căn | Ông đánh xe viết lộn dòng | Các khoản có tỉ số nhảy lung tung |
| Chặn phần dư | Khoản kế tiếp chia cho $1-r$ | Biết lúc nào được dừng |

## Thử nghĩ xem

1. Một hóa đơn có các khoản $\frac{n^3}{3^n}$. Hai tỉ số đầu là $\frac83$ và $\frac98$, tức là đang tăng. Hóa đơn có tổng không?
2. Với đá xây cầu $\frac1n$, Oliver tính tỉ số thứ $1000$, được khoảng $0{,}999$. "Nhỏ hơn $1$," cậu nói, "vậy là có tổng." Bạn hỏi lại cậu câu gì?
3. Bác Dolsemm muốn sau ngày $10$ thì về nhà, và để dành đủ tiền cho tất cả các ngày còn lại. Để bao nhiêu thì đủ? Hãy dùng cách chặn phần dư.

::: {.answers}
**Lời giải.** 1. Có. Tỉ số là $\frac13\cdot(\frac{n+1}n)^3$, tiến về $\frac13$. Đoạn tăng lúc đầu chỉ tốn vài đồng. 2. "Số nào dưới $1$ đứng trên mọi tỉ số về sau?" Cậu không kể ra được, vì tỉ số $\frac n{n+1}$ vượt qua mọi số nhỏ hơn $1$. 3. Ngày $11$ tốn $\frac{11}{2048}$, và các tỉ số từ đó trở đi không quá $\frac6{11}$. Vậy $\frac{11}{2048}\cdot\frac1{1-\frac6{11}}$ là đủ, khoảng $0{,}0118$ đồng. (Cần đúng $\frac{12}{1024}$, khoảng $0{,}0117$.)
:::

## Ghi chú lịch sử

**Đứa bé trên bậc thềm nhà thờ.** Tiêu chuẩn tỉ số mang tên Jean Le Rond d'Alembert. Vừa sinh ra, ông đã bị bỏ lại trên bậc thềm nhà thờ St Jean Le Rond ở Paris, và lấy tên theo nhà thờ ấy. Vợ một người thợ lắp kính nuôi ông lớn. Về sau ông viết cho bộ bách khoa toàn thư lớn của nước Pháp, và ở đó, năm 1754, ông đòi phải có một nền móng vững chắc cho lý thuyết giới hạn. Những suy nghĩ về giới hạn dẫn ông đến tiêu chuẩn này. Tiêu chuẩn nằm trong tập năm của bộ sách gom các bài toán học của ông, in từ năm 1761 đến năm 1780. Người mê giới hạn tìm ra tiêu chuẩn ấy thì chẳng phải tình cờ: điều đáng kể là các tỉ số đi về đâu, chứ đâu phải lúc đầu chúng ra sao.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Jean Le Rond d'Alembert", MacTutor, University of St Andrews.*

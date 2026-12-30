---
title: Số nguyên tố nào đến cửa này
form: 2
quote: "Cháu xin ghế cho Mười Một. Giờ cháu mới biết nói thế khác với xin mười một cái ghế."
by: "Oliver, lúc bê ghế trả lại bếp"
---

Trên bức tường sau nhà bà Quennadom có một cái cửa, phía trên cửa ghi $n^2+1$. Cứ một phút chuông gõ một tiếng. Tiếng đầu tiên bà lấy $n$ bằng $1$, tiếng thứ hai lấy $2$, cứ thế mãi không thôi. Mỗi lần như vậy bà tính con số ấy rồi mở cửa cho mọi số nguyên tố chia hết nó. Ở tiếng chuông thứ ba, số ấy là $10$, nên $2$ và $5$ được vào. Bà ghi tên khách vào sổ rồi lại đóng cửa.

Oliver xưa nay vẫn mến số $11$, và cậu muốn được thấy số này đến. Cậu xin một cái ghế cho Mười Một. Trong sương mù nghe câu được câu chăng, bà Quennadom đem ra mười một cái ghế. Cậu đặt đĩa bánh lên một cái rồi đứng bên cạnh chờ. Lúc ấy là buổi sáng. Bây giờ đã sang chiều, bà đếm đến tiếng chuông thứ bốn trăm, mà Mười Một vẫn chưa đến.

Khách đến muộn, hay không bao giờ đến? Và ai không cho khách vào?

![Hình 1. Cái cửa sau nhà bà Quennadom. Đĩa bánh dành cho Mười Một.](figs/01-vi.svg)

::: {.verse}
**Đĩa bánh cho Mười Một**

| Cửa sau mười một ghế con,
|   trên bày đĩa bánh hãy còn để nguyên.
| Năm, Hai, Mười Bảy qua liền,
|   Mười Ba cũng đến đứng bên hỏi hoài.
| "Bánh này không của các ngài,
|   của Mười Một đấy, còn ai nữa nào!"
| Nắng chiều đã ngả bờ rào,
|   mèo đen ngồi đấy, đĩa sao hết rồi?
:::

## Quyển sổ ghi khách

Alice xin xem quyển sổ. Trang đầu ghi thế này:

| Tiếng chuông $n$ | $n^2+1$ | Khách vào |
|:---:|:---:|:---|
| 1 | 2 | 2 |
| 2 | 5 | 5 |
| 3 | 10 | 2, 5 |
| 4 | 17 | 17 |
| 5 | 26 | 2, 13 |
| 6 | 37 | 37 |
| 7 | 50 | 2, 5 |
| 8 | 65 | 5, 13 |
| 9 | 82 | 2, 41 |
| 10 | 101 | 101 |
| 11 | 122 | 2, 61 |

Trang này không có $3$, không có $7$, $11$, $19$ hay $23$. Nhưng $53$ cũng không có, thế mà $53$ có đến, vào tiếng chuông thứ $23$, vì $23^2+1=530=10\cdot53$. Oliver thấy phấn khởi hẳn. Chuông cứ gõ mãi thì trước sau gì số nguyên tố nào cũng phải đến chứ.

Alice nhìn ra sau nhà, nơi có mặt đồng hồ mười một vạch. $11$ có chia hết $n^2+1$ hay không, đó là câu hỏi dành cho mặt đồng hồ này: con số ấy phải dừng ở $0$. Mà dừng ở đâu thì chỉ tùy vào vị trí của $n$. Đến tiếng chuông thứ $12$, $n$ lại đứng ở vạch $1$, và mọi chuyện ở tiếng thứ nhất lặp lại y nguyên. Vậy nghe hết mười một tiếng là đã xem hết những gì có thể xem. Khi $n$ ở các vị trí từ $0$ đến $10$, giá trị $n^2+1$ dừng ở

$$1,\;2,\;5,\;10,\;6,\;4,\;4,\;6,\;10,\;5,\;2.$$

Không có số $0$ nào, vậy Mười Một sẽ không bao giờ đến. Đáng lẽ từ tiếng chuông thứ mười một Oliver đã có thể đi về.

![Hình 2. Các giá trị dừng ở đâu trên hai mặt đồng hồ. Trên mặt 13 vạch có giá trị dừng ở vạch 0, màu cam. Trên mặt 11 vạch thì vạch 0 bỏ trống.](figs/02-vi.svg)

## Chẳng có ai gác cửa

"Nhưng tôi có đuổi ai đâu," bà Quennadom nói. Quả đúng như thế. Số nguyên tố $p$ chia hết $n^2+1$ nếu $n^2$ dừng ở vạch ngay trước $0$, tức là $-1$. Vậy $p$ đến được nếu $-1$ là số chính phương trên mặt đồng hồ của chính $p$, nếu không thì chịu.

Quy tắc cho $-1$ thì ta biết từ ngày đầu. Tiêu chuẩn Euler nói rằng trên mặt $p$ vạch, lũy thừa bậc $\frac{p-1}2$ của một số dừng ở $1$ nếu số đó là số chính phương, dừng ở $-1$ nếu không phải. Với $-1$, lũy thừa ấy bằng $1$ khi số mũ chẵn. Thế nên một số nguyên tố lẻ sẽ đến nếu chia cho $4$ dư $1$, và vắng mặt nếu dư $3$. Các số $5$, $13$, $17$, $29$, $37$, $41$ và $53$ đều đến, muộn nhất là ở tiếng chuông thứ $p-1$. Còn $3$, $7$, $11$, $19$ và $23$ thì không bao giờ đến.

## Cái cửa thứ hai

Cạnh cửa thứ nhất còn một cái cửa nhỏ hơn, dây leo phủ kín. Bà Quennadom gạt dây leo ra. Phía trên ghi $n^2+n+1$.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| $n^2+n+1$ | 3 | 7 | 13 | 21 | 31 | 43 | 57 | 73 | 91 | 111 |
| khách vào | 3 | 7 | 13 | 3, 7 | 31 | 43 | 3, 19 | 73 | 7, 13 | 3, 37 |

Ở đây $7$ có đến, trong khi chẳng bao giờ đến cửa thứ nhất. Nhưng $5$ lại vắng. Khó thấy quy tắc là vì có chữ $n$ đứng giữa. Giá như chỉ có một bình phương và một con số như lúc nãy thì đã hỏi được mặt đồng hồ rồi.

Vậy ta ghép cho thành hình vuông. Lấy $n=2$ và vẽ bảy ô vuông nhỏ của $n^2+n+1$: một hình chữ nhật hai nhân ba, thêm một ô rời. Rồi lấy bốn bộ như thế. Bốn hình chữ nhật hai nhân ba xếp vòng quanh được một chỗ trống ở giữa, và một trong bốn ô rời lấp vừa khít chỗ trống ấy. Ta được hình vuông năm nhân năm, còn thừa ba ô. Quả nhiên $4\cdot7=25+3$. Với $n$ nào cũng làm như vậy được, khi đó cạnh hình vuông là $2n+1$:

$$4\,(n^2+n+1)=(2n+1)^2+3.$$

![Hình 3. Bốn lần bảy ô vuông nhỏ: một hình vuông năm nhân năm, thừa ba ô.](figs/03-vi.svg)

Số nguyên tố lẻ không chia hết $4$. Vậy số ấy chia hết $n^2+n+1$ nếu chia hết vế phải, muốn thế thì $(2n+1)^2$ phải dừng ở $-3$. Khi số vạch là số lẻ thì vị trí nào cũng viết được thành $2n+1$. Chẳng hạn trên mặt $7$ vạch, vị trí $4$ cũng là chỗ của $11$, mà $11=2\cdot5+1$. Thế nên $p$ đến nếu $-3$ là số chính phương trên mặt đồng hồ $p$ vạch, hoặc nếu $p$ chính là $3$. Số $2$ không bao giờ đến, vì $n^2+n+1$ luôn là số lẻ.

Bây giờ ta có một câu hỏi trên vô số mặt đồng hồ. Đấy chính là lúc cần đến luật. Câu hỏi về $-3$ gồm hai phần, một phần hỏi về $-1$, một phần hỏi về $3$, rồi nhân hai dấu với nhau. Ký hiệu Legendre $\left(\frac ap\right)$, vốn không phải là phân số, bằng $1$ nếu $a$ là số chính phương trên mặt $p$ vạch và bằng $-1$ nếu không phải.

| $p$ | $\left(\frac{-1}p\right)$ | $\left(\frac3p\right)$ | $\left(\frac{-3}p\right)$ | $p$ chia cho $3$ dư |
|:---:|:---:|:---:|:---:|:---:|
| 5 | $1$ | $-1$ | $-1$ | 2 |
| 7 | $-1$ | $-1$ | $1$ | 1 |
| 11 | $-1$ | $1$ | $-1$ | 2 |
| 13 | $1$ | $1$ | $1$ | 1 |
| 17 | $1$ | $-1$ | $-1$ | 2 |
| 19 | $-1$ | $-1$ | $1$ | 1 |

Hai cột dấu đầu trông lộn xộn, nhưng cột thứ ba khớp với cột cuối. Lý do là thế này. Khi lật ngược câu hỏi về $3$, dấu bị đổi khi và chỉ khi $p$ chia cho $4$ dư $3$, vì bản thân $3$ cũng dư $3$. Nhưng với đúng những $p$ ấy, dấu của $-1$ cũng là dấu trừ. Hai dấu trừ khử nhau, và còn lại

$$\left(\frac{-3}p\right)=\left(\frac p3\right).$$

Trên mặt đồng hồ ba vạch chỉ có một số chính phương là $1$. Vậy đến cửa thứ hai có $3$ và tất cả các số nguyên tố chia cho $3$ dư $1$. Các số khác không bao giờ đến.

![Hình 4. Mọi số nguyên tố trên một mặt đồng hồ ba vạch. Các số ở vạch 1 đến cửa thứ hai.](figs/04-vi.svg)

Với công thức $n^2-a$ nào cũng thế. Mỗi số $a$ có riêng một mặt đồng hồ, số vạch gấp bốn lần độ lớn của $a$, nhìn vào đó là biết ai đến. Điều này ta tạm tin. Riêng với $n^2-2$ thì ta đã biết: mặt ấy có tám vạch, và các khách là số lẻ đứng ở vạch $1$ và vạch $7$.

## Danh sách khách dùng để làm gì

Có vô số số nguyên tố chia cho $3$ dư $1$ không? Giả sử có người chỉ biết một số như thế là $7$. Ta ra cửa thứ hai vào tiếng chuông thứ $3\cdot7=21$. Giá trị ở đó là $21\cdot21+21+1=463$. Số này bằng một bội của $21$ cộng thêm $1$, nên không chia hết cho $3$, cũng không chia hết cho $7$. Nhưng vẫn có số nguyên tố bước vào, mà khách của cửa này, trừ số $3$, đều thuộc đúng loại ta đang tìm. Vậy là có một số mới. Ở đây đó chính là $463$.

Danh sách nào cũng thế. Nhân tất cả các số trong danh sách, gọi tích là $P$, rồi ra cửa vào tiếng chuông thứ $3P$. Giá trị $(3P)^2+3P+1$ bằng một bội của $3P$ cộng thêm $1$. Vậy khách bước vào không phải là $3$, cũng không có trong danh sách, mà vẫn thuộc loại ấy. Không danh sách nào đủ cả. Với $7$ và $13$, ta ra cửa vào tiếng thứ $273$, và gặp $19$, $31$ cùng $127$.

Luật còn cho biết một số không nguyên tố. Fermat cho rằng các số $2^2+1$, $2^4+1$, $2^8+1$, $2^{16}+1$, cứ gấp đôi số mũ như thế, đều là số nguyên tố. Số kế tiếp là $N=2^{32}+1=4\,294\,967\,297$. Số này chia cho $4$ dư $1$, chia cho $3$ dư $2$. Vậy nếu $N$ nguyên tố thì theo luật, $3$ không phải là số chính phương trên mặt $N$ vạch. Khi đó theo tiêu chuẩn Euler, $3$ mũ $2^{31}$ phải dừng ở $-1$. Chỉ cần bình phương $31$ lần là tính được lũy thừa ấy, và nó dừng ở $10\,324\,303$. Vậy $N$ không nguyên tố, và ta biết điều đó mà chưa biết một thừa số nào.

## Cái cửa không có mặt đồng hồ

Ở tận cuối tường, Oliver tìm thấy cái cửa thứ ba, phía trên ghi $n^3-2$. Cậu đi tìm mặt đồng hồ.

Mọi số nguyên tố chia cho $3$ dư $2$ đều đến cửa này. Trong các số dư $1$ không quá $160$ thì có $31$, $43$, $109$, $127$ và $157$ đến. Nhưng $7$, $13$, $19$, $37$ và tám số nữa thì không. Cậu thử mặt ba mươi sáu vạch. Ở đó $7$ và $43$ đứng chung một vạch, mà chỉ $43$ đến.

![Hình 5. Các số nguyên tố không quá 160 chia cho 3 dư 1. Số màu xanh đến cửa thứ ba, các số kia không bao giờ đến.](figs/05-vi.svg)

Giáo sư Abel bảo cậu thôi được rồi. Người ta đã chứng minh rằng không có mặt đồng hồ nào như vậy, dù cho bao nhiêu vạch đi nữa. Điều này ta đành tạm tin. Quy tắc thì vẫn có, nhưng thuộc loại khác: trong các số ở hình trên, số đến được là số viết được thành $a^2+27b^2$, chẳng hạn $31=4+27$ và $43=16+27$. Gauss đã biết điều này. Vì sao như thế, và cái gì thay cho mặt đồng hồ, chuyện ấy viết kín nhiều cuốn sách dày, mà luật của hai ngọn đồi là trang đầu tiên.

## Con đường đã đi

![Hình 6. Con đường đã đi.](figs/06-vi.svg)

::: {.verse}
**Ai được vào cửa**

| Cửa ghi một công thức,
|   bình phương thêm một thôi.
| Chia bốn mà dư ba
|   thì đành đứng ngoài trời.
|
| Hỏi trên mặt đồng hồ,
|   rồi lật câu hỏi lại.
| Nửa trang giấy là xong
|   chuyện chờ hoài chờ mãi.
|
| Đổi sang số lập phương,
|   đồng hồ nào cũng chịu.
| Khách vẫn đến từng đoàn,
|   ai chọn, ta chưa hiểu.
:::

Chiều tối sương lên, Oliver bắt đầu dọn ghế vào. Trên chiếc ghế cuối cùng có người đang ngồi. Người ấy vai khoác cuộn dây thừng, tay cầm quả lê, và bảo mình chỉ sang xem lại sợi dây chuông, mười một năm rồi chắc phải mòn.

Bà Quennadom nhìn ông một lúc lâu. Bảy không bao giờ đến cửa nhà bà, bà nói, mà Mười Một cũng không. Cả hai chia cho bốn đều dư ba. Ông Pirrakarr gật đầu. Ông đã tính ra từ hồi mùa xuân.

"Chào buổi sáng," ông nói. Lúc ấy là tám giờ mười lăm tối, nhưng hai người còn phải chào bù nhiều buổi sáng lắm.

Ngay tối hôm đó hai người còn đồng ý với nhau thêm một chuyện. Đừng ai tin vào thửa ruộng với quả chuông chỉ vì có hai người già kể thế. Vậy liệu có thể làm lại tất cả ngay trên bàn bếp, với một cái đĩa, một sợi chỉ và một nắm đậu không?

## Bí mật toán học

> **Cửa thứ nhất:** số nguyên tố lẻ $p$ chia hết $n^2+1$ với một số nguyên $n$ nào đó khi và chỉ khi $p\equiv1\pmod4$.
>
> **Với số 2:** số nguyên tố lẻ $p$ chia hết $n^2-2$ với một $n$ nào đó khi và chỉ khi $p\equiv1$ hoặc $p\equiv7\pmod8$.
>
> **Cửa thứ hai:** số nguyên tố lẻ $p$ chia hết $n^2+n+1$ với một $n$ nào đó khi và chỉ khi $p=3$ hoặc $p\equiv1\pmod3$. Lý do là
> $$4(n^2+n+1)=(2n+1)^2+3\quad\text{và}\quad\left(\frac{-3}p\right)=\left(\frac p3\right)\text{ với }p>3.$$
>
> **Tiêu chuẩn Pépin:** nếu $F=2^{2^m}+1$ với $m\ge1$ là số nguyên tố thì $3^{\frac{F-1}2}\equiv-1\pmod F$.

Dấu $\equiv$ kèm $\pmod4$ nói rằng hai vế dừng ở cùng một vạch trên mặt đồng hồ bốn vạch. "Khi và chỉ khi" nghĩa là những số nguyên tố ấy đến, và ngoài ra không còn số nào khác. Trong $2^{2^m}$ thì $2^m$ là số mũ, nên với $m=3$ ta được $2^8+1=257$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chỉ cần thử một vòng | Mười một tiếng chuông cho Mười Một | Phân biệt đến muộn với không bao giờ đến |
| Chia hết là dừng ở $0$ | $-1$ là số chính phương, hoặc không | Đổi chuyện chia hết thành câu hỏi về số chính phương |
| Ghép thành hình vuông | Bốn lần bảy là năm nhân năm và ba ô | Bỏ được chữ $n$ đứng giữa |
| Hỏi về $-3$ rồi lật ngược | Một mặt đồng hồ ba vạch | Trả lời một lần cho vô số số nguyên tố |
| Ra cửa vào tiếng $3P$ | Lại có khách mới | Có vô số số nguyên tố chia cho $3$ dư $1$ |
| Một lũy thừa của $3$ | $10\,324\,303$ thay vì $-1$ | Cho biết $4\,294\,967\,297$ không nguyên tố |

## Thử nghĩ xem

1. Số $73$ có đến cửa thứ nhất không, có đến cửa thứ hai không? Hãy trả lời mà không tính giá trị nào. Sau đó tìm trong bảng một tiếng chuông cho cửa thứ hai.
2. Số $2$ cứ hai tiếng chuông lại đến cửa thứ nhất một lần, còn cửa thứ hai thì không bao giờ. Vì sao?
3. Cửa thứ tư có công thức $n^2+n-1$. Lại nhân với $4$ xem. Những số nguyên tố nào đến, và mặt đồng hồ nào biết điều đó?

::: {.answers}
**Lời giải.** 1. Chia cho $4$ dư $1$, chia cho $3$ cũng dư $1$, nên $73$ đến cả hai cửa. Ở cửa thứ hai, $73$ có mặt vào tiếng chuông thứ $8$. Ở cửa thứ nhất thì vào tiếng thứ $27$, vì $27^2+1=730$. 2. Nếu $n$ là số lẻ thì $n^2$ là số lẻ và $n^2+1$ là số chẵn. Nhưng $n^2+n=n(n+1)$ luôn là số chẵn, vì trong hai số liền nhau có một số chẵn, thành ra $n^2+n+1$ là số lẻ. 3. $4(n^2+n-1)=(2n+1)^2-5$, vậy $5$ phải là số chính phương trên mặt đồng hồ $p$ vạch, hoặc $p$ là $5$. Vì $5$ chia cho $4$ dư $1$ nên lật ngược mà dấu giữ nguyên. Mặt đồng hồ năm vạch biết câu trả lời: $5$ đến, và mọi số nguyên tố ở vạch $1$ và vạch $4$ cũng đến. Các giá trị $1$, $5$, $11$, $19$, $29$, $41$, $55$ đều khớp.
:::

## Ghi chú lịch sử

**Bốn mươi chín năm chưa biết tên.** Năm 1729, Goldbach viết cho Euler: Fermat cho rằng mọi số $2^{2^m}+1$ đều là số nguyên tố, ông có biết không? Muộn nhất là năm 1732, Euler đã tìm ra rằng $641$ chia hết $2^{32}+1$. Với những số lớn hơn, tính một lũy thừa của $3$ thường dễ hơn tìm một thừa số. Năm 1961, Hurwitz và Selfridge tính lũy thừa ấy cho $2^{2^{14}}+1$, một số có gần năm nghìn chữ số. Kết quả không dừng ở $-1$, vậy số này không nguyên tố, tức là phải có ít nhất hai vị khách. Người đầu tiên lộ mặt ngày 3 tháng 2 năm 2010, bốn mươi chín năm sau.

*Nguồn: MacTutor History of Mathematics, "Leonhard Euler", và W. Keller, "Prime factors of Fermat numbers and complete factoring status", prothsearch.com, truy cập ngày 31 tháng 12 năm 2026.*

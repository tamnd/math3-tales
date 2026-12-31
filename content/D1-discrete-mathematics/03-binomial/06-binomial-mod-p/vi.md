---
title: Bậc thang trong nắng nghiêng
form: 2
quote: "Sơn còn ướt trên các viên đá lẻ. Xin các chú mèo đi trên những viên đá chẵn."
by: "Giấy báo trên bậc thang bến cảng vào tháng mười hai"
---

Chỉ còn một hộp sơn trắng, và trên nắp hộp ghi "đủ cho 250 viên đá". Tháng mười hai nào người ta cũng bơm cạn bến cảng một tuần để sửa chữa, còn thuyền thì đợi ở bên ngoài. Khi ấy bậc thang lộ ra xuống tận bậc $31$, và bà trông bậc thang sơn trắng những viên đá mang số lẻ. Khi nước đã trở lại, thuyền về trong bóng tối sớm của mùa đông cứ nhìn những viên trắng mà tìm ra bậc thang. Nhưng một hộp có đủ không? $32$ bậc trên cùng có $1+2+3+\dots+32=528$ viên đá.

"Có bao nhiêu viên lẻ thì bà chưa bao giờ ghi lại," bà nói. "Đến lúc hết sơn thì bà mới biết."

Alice từ trước đã tự hỏi những viên đá nào lẻ. Oliver gọt bút chì, định bụng tính hết $528$ con số. Các số ở bậc $31$ có tới chín chữ số.

## Phép cộng cho người lười

Không cần biết các con số. Mỗi viên đá là tổng của hai viên ngay trên, và với một tổng thì có thể biết chẵn hay lẻ mà không phải tính. Lẻ cộng lẻ ra chẵn, chẵn cộng chẵn ra chẵn, chỉ có một lẻ và một chẵn mới ra lẻ. Các viên ở mép mang số $1$, nên chúng lẻ. Cách tính này gọi là tính **theo mô-đun 2**: với mỗi số, ta chỉ giữ lại số dư khi chia cho $2$, số lẻ dư $1$, số chẵn dư $0$.

![Hình 1. Tám bậc đầu tiên. Viên trắng là số lẻ, viên tối là số chẵn.](figs/01-vi.svg)

Thế là họ đi xuống, tay cầm chổi sơn và bút chì. Bậc $3$ trắng hết. Bậc $4$ gần như tối hết, vì chỗ nào cũng là lẻ đứng cạnh lẻ mà ra chẵn, chỉ có hai đầu là trắng. Rồi màu trắng lại lớn dần từ hai đầu, cho đến bậc $7$ thì trắng hết. Còn bậc $8$ có hai viên trắng và bảy viên tối.

## Bậc thang tự chép lại mình

"Lại bắt đầu từ đầu rồi," Alice nói, và cô không hề nói quá. Hãy nhìn bậc $4$. Hai đầu trắng đứng cách xa nhau, ở giữa là những viên tối. Bên dưới mỗi đầu, phép cộng bắt đầu y như ở đỉnh bậc thang: một viên lẻ duy nhất, chung quanh toàn số chẵn. Vì vậy, bên dưới mỗi đầu, bốn bậc trên cùng phải hiện ra một lần nữa. Hai bản sao không chạm nhau trước bậc $7$. Ở đó chúng đứng sát cạnh nhau, mỗi bản rộng bằng bậc $3$, mà bậc $3$ thì trắng hết.

![Hình 2. Các bậc từ 4 đến 7 chứa hai bản sao của các bậc từ 0 đến 3, ở giữa là một tam giác tối.](figs/02-vi.svg)

Lý do ấy dùng lại được. Bậc $7$ trắng hết, nên bậc $8$ tối hết trừ hai đầu. Vậy tám bậc trên cùng hiện ra hai lần ở bên dưới, cạnh nhau, cho đến khi bậc $15$ trắng hết. Rồi đến mười sáu bậc, rồi ba mươi hai bậc. Mỗi lần bậc thang cao gấp đôi, ta lại có cùng một hình ba lần: một lần ở trên và hai lần ở dưới, vây quanh một tam giác tối đứng chúc đầu xuống.

Bây giờ đếm được số viên cần sơn. Hai bậc trên cùng có $3$ viên trắng. Bốn bậc trên cùng có $3\cdot3=9$, tám bậc có $27$, mười sáu bậc có $81$.

| Các bậc | Tất cả viên đá | Viên trắng |
|---|---|---|
| $2$ bậc đầu | $3$ | $3$ |
| $4$ bậc đầu | $10$ | $9$ |
| $8$ bậc đầu | $36$ | $27$ |
| $16$ bậc đầu | $136$ | $81$ |
| $32$ bậc đầu | $528$ | $243$ |

Có $243$ viên trắng. Hộp sơn đủ dùng, còn thừa sơn cho bảy viên nữa.

![Hình 3. Nhìn từ trên xuống 32 bậc đầu. Chỉ vẽ 243 viên đá lẻ.](figs/03-vi.svg)

Khi viên đá cuối cùng đã khô, họ lại leo lên. Mặt trời xuống thấp trên bến cảng, và nhìn từ trên cao, bậc thang nằm dưới chân họ như bạn thấy trong hình. Ba tam giác nhỏ ghép thành một tam giác lớn hơn, ba tam giác ấy lại ghép thành một tam giác lớn hơn nữa, và cứ thế. Hình này được gọi là **tam giác Sierpiński**.

::: {.verse}
**Sơn trắng**

| Lẻ thêm lẻ nữa: tối rồi,
| Lẻ thêm chẵn, trắng sáng ngời một viên.
| Một viên trắng ở đầu tiên,
| Lan ra cho đến trắng nguyên bậc này.
| Bậc sau, hai mép trắng đây,
| Mỗi bên lại trải xuống đầy như xưa.
| Gấp ba, sơn vẫn còn thừa,
| Gấp ba lần nữa là vừa hộp sơn.
:::

## Những viên nào ở bậc 10?

Bậc $10$ có bốn viên trắng: $1$, $45$, $45$ và $1$, ở các vị trí $0$, $2$, $8$ và $10$. Cả bậc lẫn vị trí đều đếm từ số $0$. Có thể nhìn ra các vị trí ấy từ chính số mười không?

Hãy bắt đầu từ bậc $8$. Bậc này chỉ trắng ở vị trí $0$ và vị trí $8$, và bên dưới mỗi viên trắng ấy có một bản sao của bậc thang bắt đầu. Bậc $10$ nằm dưới đó hai bậc. Vậy nó ứng với bậc $2$ của mỗi bản sao.

Bậc $2$ là $1$, $2$, $1$, trắng ở các vị trí $0$ và $2$. Bản sao bên trái bắt đầu ở vị trí $0$, nên cho bậc $10$ hai vị trí trắng $0$ và $2$. Bản sao bên phải bắt đầu ở vị trí $8$, nên phải cộng thêm $8$. Ta được các vị trí $8+0=8$ và $8+2=10$. Thế là đủ cả bốn.

![Hình 4. Trước hết thêm 8 hoặc không, rồi thêm 2 hoặc không. Ta được bốn vị trí trắng của bậc 10.](figs/04-vi.svg)

Vậy bốn vị trí ấy do hai phần của số mười mà ra:

$$10=8+2.$$

Với bậc nào cũng làm được như thế. Chỉ dùng các số $1,2,4,8,16,\dots$, số sau gấp đôi số trước. Hãy bớt đi số lớn nhất còn bớt được, rồi làm tiếp với phần còn lại. Với mỗi phần, ta được chọn: cộng vào hay bỏ ra. Vì thế mỗi phần làm số viên trắng tăng gấp đôi. Bậc $31=16+8+4+2+1$ có năm phần và $2\cdot2\cdot2\cdot2\cdot2=32$ viên trắng, nghĩa là trắng hết. Bậc $32$ có một phần và hai viên trắng.

Máy tính cũng viết các số theo đúng kiểu ấy. Máy xét lần lượt các phần $8,4,2,1$, phần nào có thì viết $1$, phần nào không có thì viết $0$. Trong số mười có $8$, không có $4$, có $2$, không có $1$. Vậy trong **hệ nhị phân**, số mười viết là $1010$.

"Bậc 100, vị trí 37," bà cụ ra đề. Đó là một số có $28$ chữ số, và chẳng ai viết ra. Ta có $100=64+32+4$ và $37=32+4+1$. Số $1$ không có trong các phần của $100$, nên không ghép được $37$ từ các phần ấy. Viên đá đó chẵn. Viên bên cạnh, ở vị trí $36=32+4$, thì lẻ.

## Những số dư khác

Có nhất thiết phải là số hai không? Ta cũng có thể hỏi những viên đá nào chia hết cho $3$, hay cho $7$. Bậc $7$ nhìn thật thích mắt:

$$1,\ 7,\ 21,\ 35,\ 35,\ 21,\ 7,\ 1.$$

Mọi số nằm giữa hai đầu đều chia hết cho $7$. Oliver đoán rằng bậc nào cũng thế, các số bên trong chia hết cho số thứ tự của bậc. Nhưng bậc $4$ có số $6$ ở giữa, và $6$ không chia hết cho $4$.

Muốn biết vì sao hai bậc khác nhau, cứ hỏi người cầm lái. Có thể chọn đội ba người từ bảy người rồi chọn người cầm lái trong đội, hoặc chọn người cầm lái trước rồi chọn thêm hai trong sáu người còn lại. Vậy $3\cdot35=7\cdot15$. Số $7$ là ước của vế phải, nên cũng là ước của $3\cdot35$. Mà $7$ là **số nguyên tố**, và một số nguyên tố đã là ước của một tích thì phải là ước của một trong các thừa số (chương 9 của tập F1). Nó không phải là ước của $3$, vậy nó là ước của $35$. Với bậc $4$, cũng phép đếm ấy cho $2\cdot6=4\cdot3$. Nhưng $4$ không phải số nguyên tố. Tích $2\cdot6=12$ chia hết cho $4$, vì số $2$ và số $6$ mỗi số góp vào một thừa số $2$. Đứng riêng thì cả $2$ lẫn $6$ đều không chia hết cho $4$.

| Bậc | Các viên đá giữa hai đầu | Chia cho số thứ tự của bậc |
|---|---|---|
| $5$ | $5,\ 10,\ 10,\ 5$ | $1,\ 2,\ 2,\ 1$ |
| $7$ | $7,\ 21,\ 35,\ 35,\ 21,\ 7$ | $1,\ 3,\ 5,\ 5,\ 3,\ 1$ |
| $4$ | $4,\ 6,\ 4$ | $1$, không chia hết, $1$ |

Vậy với mỗi số nguyên tố $p$, bậc $p$ trống ở giữa, nếu chỉ giữ lại số dư khi chia cho $p$.

Bên dưới thì sao? Hãy lấy số dư khi chia cho $3$. Bậc $3$ là $1,0,0,1$, và bên dưới hai đầu, ba bậc trên cùng lại hiện ra, cạnh nhau. Bậc $5$ là $1,2,1,1,2,1$. Ở giữa có hai số $1$ gặp nhau, mà $1+1=2$. Vì thế bậc $6$ là $1,0,0,2,0,0,1$, và ba bản sao bắt đầu từ đó. Trong bản sao ở giữa, số nào cũng gấp đôi: $1$ thành $2$, còn $2$ thành $4$, tức là dư $1$. Bởi vậy trong hình, hai màu của bản sao này đổi chỗ cho nhau. Vậy chín bậc trên cùng chứa ba bậc trên cùng $1+2+3=6$ lần.

![Hình 5. Hai mươi bảy bậc trên cùng với số dư khi chia cho 3. Ô trống là các số chia hết cho 3. Trong các bản sao ở giữa, hai màu đổi chỗ cho nhau.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Bậc 11 có ba phần là 8, 2 và 1. Vậy bậc này có 2 · 2 · 2 = 8 viên trắng, dưới mỗi viên là tổng cho biết vị trí của viên ấy.](figs/06-vi.svg)

Bà cụ đậy hộp sơn lại. Phần sơn dành cho bảy viên cuối, bà đem sơn cửa nhà mình, rồi treo tờ giấy báo cho lũ mèo. Euclid đọc bằng cách bước luôn lên tờ giấy.

Trời tối, và những viên đá trắng vẫn còn nhìn thấy được rất lâu. Giờ đây Alice biết trong $528$ viên đá thì những viên nào lẻ, mà hầu như chẳng phải tính con số nào. Bạn còn muốn biết điều gì nữa về một viên đá mà không cần đến con số của nó?

## Bí mật toán học

> **Mô-đun.** Hai số nguyên gọi là **đồng dư theo mô-đun** $p$ nếu chúng có cùng số dư khi chia cho $p$. Ta viết $a\equiv b\pmod p$.
>
> **Bậc của một số nguyên tố.** Nếu $p$ là số nguyên tố và $0<k<p$ thì $p$ là ước của $\binom pk$. Đó là các số đứng trước $x,x^2,\dots,x^{p-1}$ trong $(1+x)^p$. Theo mô-đun $p$, các số ấy đều bằng $0$, và chỉ còn lại hai đầu:
>
> $$(1+x)^p\equiv1+x^p\pmod p.$$
>
> **Hai bản sao.** Cho $0\le r<2^m$. Ở bậc $2^m+r$, các viên đá lẻ nằm ở những vị trí $k$ và $2^m+k$, với $k$ chạy qua các vị trí của viên đá lẻ ở bậc $r$.
>
> **Số viên đá lẻ.** Nếu biểu diễn nhị phân của $n$ có $s$ chữ số một thì bậc $n$ có đúng $2^s$ viên đá lẻ.
>
> **Viên nào lẻ?** Số $\binom nk$ lẻ khi và chỉ khi ở mỗi hàng nhị phân mà $k$ có chữ số một thì $n$ cũng có chữ số một.
>
> **Định lý Lucas.** Cho $p$ là số nguyên tố. Viết $n$ và $k$ trong hệ cơ số $p$. Gọi $n_0$ và $k_0$ là các chữ số hàng đơn vị, $n_1$ và $k_1$ là các chữ số ở hàng cao hơn liền kề, cứ thế cho đến $n_m$ và $k_m$. Nếu $k$ có ít chữ số hơn thì thêm các số $0$ vào đằng trước. Khi đó
>
> $$\binom nk\equiv\binom{n_0}{k_0}\binom{n_1}{k_1}\cdots\binom{n_m}{k_m}\pmod p.$$
>
> Ký hiệu $a\equiv b\pmod p$ đọc là "$a$ đồng dư với $b$ theo mô-đun $p$". Hệ cơ số $p$ dùng các chữ số từ $0$ đến $p-1$, và các hàng có giá trị $1,p,p^2,\dots$. Nếu một chữ số của $k$ lớn hơn chữ số của $n$ ở cùng hàng thì thừa số ấy bằng $0$, và $p$ là ước của $\binom nk$. Chẳng hạn trong hệ cơ số $3$, viết từ hàng cao xuống như thường lệ, $10=9+1$ có các chữ số $1,0,1$, còn $4=3+1$ có các chữ số $0,1,1$. Ở hàng giữa, $1$ lớn hơn $0$. Vậy $\binom{10}4=210$ chia hết cho $3$. Câu chuyện đã cho thấy định lý Lucas với $p=2$. Với các số nguyên tố khác, định lý được nêu ở đây mà không chứng minh. Chứng minh ấy bắt đầu từ $(1+x)^p\equiv1+x^p$, trong đó ta so từng số đứng trước mỗi lũy thừa của $x$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tính theo mô-đun $2$ | Viên trắng và viên tối | Tô màu bậc thang mà không cần các con số |
| Hai bản sao | Hai đầu, hai bậc thang mới | Giải thích hoa văn cho mọi bậc |
| Biểu diễn nhị phân | $10=8+2$, hai phần | Đếm số viên đá lẻ của một bậc |
| Bậc của số nguyên tố | Bậc $7$ trống ở giữa | Tìm những số chia hết cho một số nguyên tố |
| Định lý Lucas | So từng chữ số | Cho số dư của một viên đá mà không cần con số ấy |

## Thử nghĩ xem

1. Ở bậc $12$ có bao nhiêu viên đá lẻ, và ở những vị trí nào?
2. Khi bậc thang dài mãi ra, số viên trắng nhiều hơn hay ít hơn một nửa? Hãy xem $32$ bậc đầu, rồi $64$ bậc đầu.
3. Vì sao $2^7-2$ chia hết cho $7$? Hãy cộng cả bậc $7$ lại.

::: {.answers}
**Lời giải.** 1. Ta có $12=8+4$, tức là hai phần. Vậy có bốn viên lẻ, ở các vị trí $0$, $4$, $8$ và $12$. 2. Trong $32$ bậc đầu là $243$ trong số $528$ viên, đã ít hơn một nửa. Trong $64$ bậc đầu có $3\cdot243=729$ viên trắng trong số $64\cdot65:2=2080$ viên, khoảng một phần ba. Mỗi lần bậc thang cao gấp đôi, số viên trắng tăng gấp ba, còn số tất cả các viên tăng gần gấp bốn. Vì thế sau mỗi lần như vậy, tỉ lệ viên trắng chỉ còn khoảng ba phần tư, và rồi sẽ xuống gần $0$ bao nhiêu cũng được. 3. Tổng của bậc $7$ là $2^7=128$. Hai đầu cho $2$, và mọi số ở giữa đều chia hết cho $7$. Vậy $128-2=126=7\cdot18$. Với số nguyên tố nào cũng làm được như thế.
:::

## Ghi chú lịch sử

**Chữ số và số nhớ.** Năm 1852, Ernst Kummer tìm ra cách biết con số trên một viên đá chia được cho số nguyên tố $p$ bao nhiêu lần. Hãy viết $k$ và $n-k$ trong hệ cơ số $p$, cộng lại như ở trường, và đếm xem phải nhớ mấy lần. Trong $\binom nk$ có đúng từng ấy thừa số $p$. Édouard Lucas đưa ra quy tắc về các chữ số vào năm 1878. Năm 1899, James Glaisher đếm số viên đá lẻ của một bậc và thấy mỗi chữ số một trong biểu diễn nhị phân làm số ấy tăng gấp đôi.

*Nguồn: Andrew Granville, "Arithmetic Properties of Binomial Coefficients", https://dms.umontreal.ca/~andrew/Binomial/intro.html, và OEIS A001316, https://oeis.org/A001316*

**Một tam giác trong nghệ thuật xưa.** Wacław Sierpiński mô tả tam giác gồm những tam giác vào năm 1915, trong một bài báo bốn trang. Ông quan tâm đến hình này vì đó là một đường cong rẽ nhánh ở mọi điểm. Những hoa văn kiểu ấy thì cổ hơn nhiều. Có thể thấy chúng trong nghệ thuật Ý thế kỷ 13, dĩ nhiên chỉ với vài cỡ tam giác.

*Nguồn: MathWorld, "Sierpiński Sieve", https://mathworld.wolfram.com/SierpinskiSieve.html*

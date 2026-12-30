---
title: Hang trong hang
form: 2
quote: "Mỗi cổng hai bát, một cổng bốn con dê. Phép tính đúng, vậy đàn dê sai."
by: "Oliver, ghi dưới bài toán của mình"
---

Ở Đồi Chuông, muối đắt lắm, nên bác Gunnakarr chăn dê không bao giờ mua thừa một cái bát. Trước mỗi cổng mở được, bác đặt hai bát muối, vì mỗi cổng có hai người gọi: một số và số đối xứng với nó. Một con dê rung số của mình, gian bình phương số ấy rồi giữ lại số dư, và cổng mang số dư đó mở ra. Hai người gọi, hai bát, chẳng ai chen ai.

Thế mà ở gian 77 lại có chuyện. Hai đàn dê cùng ngủ ở đó, chuông của chúng mang các số từ 1 đến 76. Hôm thứ Hai, trước cổng 15 có dê 13 và dê 64, mỗi con chúi mũi vào một bát, và như thế là phải, vì $13+64=77$. Nhưng đứng sau chúng còn có dê 20 và dê 57, hai con này cũng đã rung chuông mở cổng 15. Cả bốn đều làm đúng. Sao một cổng lại có đến bốn người gọi, và ở một gian như thế thì cần bao nhiêu bát?

![Hình 1. Cổng 15 của gian 77. Bốn con dê đã mở được cổng, mà chỉ có hai bát muối.](figs/01-vi.svg)

::: {.verse}
**Hai bát muối**

| "Mua hai bát muối là vừa,
|     Hai người một cổng, từ xưa vẫn hai."
| Sáng nay bốn cổ vươn dài,
|     Bốn con đều đúng, biết ai mà đòi?
|
| Mười ba có bạn hẳn hoi,
|     Hai mươi cũng có bạn ngồi kề bên.
| Cỡ gian hai số ghép nên,
|     Bác ơi, ra chợ mua thêm bát về!
:::

## Gọi một lần, hai gian cùng nghe

Oliver soát lại phép tính. Ở câu chuyện đầu tiên, ta đã thấy vì sao một cổng không có quá hai người gọi, và lý do ấy dùng đến số nguyên tố: số nguyên tố là ước của một tích thì phải là ước của một trong các thừa số. Nhưng $77=7\cdot11$ không phải là số nguyên tố. Vậy lý do ấy không dùng được ở đây. Có điều, như thế vẫn chưa giải thích được con số bốn.

Cô bé Alice áp tai vào vách. Gian 77 là một căn phòng lớn, nhưng nghe như hai phòng. Nếu một số chia hết cho $77$ thì nó chia hết cho $7$ và chia hết cho $11$. Ngược lại, nếu một số chia hết cho cả $7$ lẫn $11$ thì nó chia hết cho $77$, vì $7$ và $11$ không có ước chung nào ngoài $1$. Thế là câu hỏi về $77$ tách thành hai câu hỏi nhỏ:

$$x^2\equiv15\pmod{77}\quad\text{nghĩa là}\quad x^2\equiv1\pmod7\;\text{ và }\;x^2\equiv4\pmod{11}.$$

Đó là vì $15$ chia cho $7$ dư $1$, chia cho $11$ dư $4$. Trong gian 7, những người gọi được cổng 1 là $1$ và $6$. Trong gian 11, những người gọi được cổng 4 là $2$ và $9$. Bây giờ một con dê phải đúng ở cả hai gian cùng lúc. Ở mỗi bên nó được chọn tùy ý, nên có $2\cdot2=4$ cách.

| | chia cho 11 dư 2 | chia cho 11 dư 9 |
|---|---|---|
| **chia cho 7 dư 1** | 57 | 64 |
| **chia cho 7 dư 6** | 13 | 20 |

**Định lý thặng dư Trung Hoa** nói rằng mỗi cách chọn hai số dư ứng với đúng một số từ $0$ đến $76$. Vậy có đúng bốn con dê này, không có con thứ năm.

![Hình 2. Các số từ 0 đến 76. Hàng cho số dư khi chia cho 7, cột cho số dư khi chia cho 11. Hai hàng và hai cột tô màu cắt nhau ở bốn chỗ.](figs/02-vi.svg)

Hang trong hang là như vậy. Gọi một lần vào gian 77 cũng là gọi cùng lúc vào gian 7 và gian 11.

## Một bên đóng là đủ

Bốn người gọi, hay hai, hay bao nhiêu? Hãy xem cổng 5. Trong gian 11, cổng này mở cho $4$ và $7$. Trong gian 7, cổng 5 đóng. Con dê nào muốn mở cổng 5 của gian 77 thì phải đúng ở cả hai bên, mà ở một bên thì chẳng ai đúng. Vậy không con nào đến.

![Hình 3. Cổng 5 của gian 77. Một trong hai bên của nó đóng, nên nó cũng đóng.](figs/03-vi.svg)

Một cổng của gian 77 chỉ mở khi cả hai bên cùng mở. Ta chỉ xét $60$ cổng mang số nguyên tố cùng nhau với $77$. Ở mỗi bên có một nửa số cổng mở, nên ở đây có một phần tư mở, tức là $15$ cổng, mỗi cổng bốn người gọi. Chuyện ở gian 15 trong câu chuyện đầu tiên cũng là như thế: cổng 4 có bốn người gọi, cổng 1 cũng vậy.

Với ba số nguyên tố lẻ khác nhau, mỗi cổng có tám người gọi hoặc không có ai. Với bốn số nguyên tố thì là mười sáu hoặc không có ai. Số người gọi ở các bên được nhân với nhau.

## Cùng một số nguyên tố, hai lần

Còn gian 25? Oliver coi nó là hai gian 5 và chờ đợi bốn người gọi. Nhưng lý lẽ về hai bên cần hai số không có ước chung, mà $5$ với $5$ thì có. Một số chia hết cho $5$, rồi lại chia hết cho $5$ lần nữa, chưa chắc đã chia hết cho $25$.

Ta hãy xem một ví dụ. Ai gọi được cổng 24, tức là cổng cuối, cổng $-1$? Trong gian 5, những người gọi được $-1$ là $2$ và $3$. Ai gọi đúng ở gian 25 thì cũng phải đúng ở gian 5. Vậy ở đó người ấy là $2$ hoặc $3$, và ứng với $2$ có năm ứng viên $2+5t$:

| $t$ | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Ứng viên $2+5t$ | 2 | 7 | 12 | 17 | 22 |
| Bình phương modulo 25 | 4 | 24 | 19 | 14 | 9 |

![Hình 4. Người gọi 2 của gian 5 có năm ứng viên ở phía trên, trong gian 25. Đúng một ứng viên, số 7, mở được cổng 24.](figs/04-vi.svg)

Chỉ một ứng viên đúng, là $7$, và số đối xứng với nó là $18$. Đây không phải chuyện tình cờ. Bình phương là $(2+5t)^2=4+20t+25t^2$, và modulo $25$ thì phần cuối biến mất. Mỗi lần $t$ tăng một, ta cộng thêm $20$, và sau năm bước ta gặp đủ cả năm số dư chia cho $5$ dư $4$. Một trong số đó là $24$. Vậy mỗi người gọi có đúng một cách đi lên gian 25, rồi cũng theo cách ấy mà lên gian 125 và cao hơn nữa. Đó là **nâng nghiệm**, gắn với cái tên Hensel. Với lũy thừa của một số nguyên tố lẻ, mỗi cổng có hai người gọi hoặc không có ai, giống như với chính số nguyên tố ấy, miễn là số nguyên tố không là ước của số ghi trên cổng.

## Số hai thì khác

Với số nguyên tố $2$, cách nâng nghiệm bị hỏng. Phần giữa của bình phương, lúc nãy là $20t$, vốn đã chứa sẵn một thừa số $2$, nên nó không đến được mọi chỗ. Hãy xem gian 8. Mọi số lẻ đều có dạng $2m+1$, và bình phương của nó là $4m(m+1)+1$. Trong hai số liền nhau $m$ và $m+1$ có một số chẵn. Vậy $4m(m+1)$ chia hết cho $8$, và bình phương của mọi số lẻ đều có số dư $1$. Bốn người gọi $1$, $3$, $5$ và $7$ cùng đứng ở cổng 1, còn các cổng 3, 5 và 7 không có ai.

![Hình 5. Những người gọi được cổng 1 trong các gian 2, 4, 8, 16 và 32. Từ gian 8 trở đi có bốn người.](figs/05-vi.svg)

Từ gian 8 trở đi thì luôn như vậy: một cổng lẻ mở khi và chỉ khi số của nó chia cho $8$ dư $1$, và khi ấy nó có bốn người gọi. Trong gian 32, đó là các cổng 1, 9, 17 và 25. (Một chương trình đã kiểm tra điều này cho các gian đến 128. Với mọi gian lớn hơn, ở đây ta tạm tin mà chưa chứng minh.)

Vậy đây là số bát, cho những cổng mang số nguyên tố cùng nhau với cỡ của gian.

| Phần của cỡ | Số người gọi nếu mở | Khi nào thì mở? |
|---|---|---|
| lũy thừa của một số nguyên tố lẻ $p$ | 2 | khi cổng ấy mở trong gian $p$ |
| 4 | 2 | khi số của cổng chia cho 4 dư 1 |
| 8, 16, 32, ... | 4 | khi số của cổng chia cho 8 dư 1 |

Rồi nhân số người gọi của tất cả các phần. Với $120=8\cdot3\cdot5$, cổng 1 cần $4\cdot2\cdot2=16$ bát.

## Người gọi mang theo phương trình

Dê số 6 của gian 11 đến với một mảnh giấy. Trên giấy viết $x^2+3x+1\equiv0$, và nó muốn biết mình có phải là nghiệm không, và còn ai nữa. Đây không phải là một bình phương, nhưng ta có thể làm cho nó thành bình phương. Nhân với $4$ rồi thêm vào chỗ còn thiếu:

$$4(x^2+3x+1)=(2x+3)^2-5.$$

Vậy $2x+3$ phải là người gọi được cổng 5, tức là $4$ hoặc $7$. Từ $2x+3\equiv4$ ta được $x=6$, và từ $2x+3\equiv7$ ta được $x=2$. Đó là dê số 6 và dê số 2.

![Hình 6. Hình vuông cạnh 2x + 3 gồm bốn mảnh. Bớt đi 5 ô vuông nhỏ, ta được 4 lần vế trái của phương trình.](figs/06-vi.svg)

Cách làm này gọi là **bổ sung thành bình phương**. Với $ax^2+bx+c\equiv0$ trong gian của một số nguyên tố lẻ $p$ không là ước của $a$, cánh cổng cần hỏi là $D=b^2-4ac$. Nếu nó mở thì có hai nghiệm, nếu nó đóng thì vô nghiệm, còn nếu $D\equiv0$ thì có một nghiệm. Vậy mọi phương trình bậc hai đều là câu hỏi về một cánh cổng.

## Điều mà bốn con dê để lộ

Quay lại cổng 15, Alice ngắm dê 13 và dê 57. Bình phương của cả hai đều để lại $15$, nên $77$ là ước của $57^2-13^2=(57-13)(57+13)=44\cdot70$. Nhưng $77$ không là ước của $44$, cũng không là ước của $70$. Vậy các thừa số nguyên tố của nó nằm rải ở cả hai: ước chung lớn nhất của $44$ và $77$ là $11$, của $70$ và $77$ là $7$. Hai người gọi cùng một cổng mà không đối xứng nhau sẽ **phân tích được số ấy ra thừa số**.

![Hình 7. Bốn người gọi được cổng 15. Hai đôi đối xứng có tổng 77. Hai số không cùng đôi thì có hiệu cho ra một ước của 77.](figs/07-vi.svg)

Với $77$ thì chẳng ai cần đến cách này. Nhưng hãy lấy tích của hai số nguyên tố bí mật, mỗi số dài hàng trăm chữ số. Tính đến tháng 12 năm 2026, chưa ai biết một phương pháp nhanh để tìm ra hai thừa số ấy bằng máy tính thông thường. Vì thế cũng chưa ai biết cách tìm nhanh cả bốn người gọi của một cổng, vì cách ấy sẽ cho luôn các thừa số. Còn ai biết hai số nguyên tố thì tìm ra người gọi rất dễ: ở mỗi bên dùng phương pháp của câu chuyện trước, rồi ghép lại. Trong một gian như thế, người ta giữ được bí mật, và ngoài đời người ta vẫn làm vậy.

Bác Gunnakarr mua thêm cho mỗi cổng mở hai cái bát nữa. Bác không hỏi gì đến gian 120.

## Con đường đã đi

![Hình 8. Các bước của câu chuyện.](figs/08-vi.svg)

::: {.verse}
**Bức vách mỏng**

| Một tiếng, hai gian nghe,
| Hai bên cùng mở cổng
| Thì bốn con cùng về.
| Đóng một bên: sân trống.
|
| Năm lên hai mươi lăm,
| Hai người vẫn là hai.
| Riêng số hai lắm chuyện:
| Bốn số lẻ chen vai.
|
| Biết bốn người một cổng,
| Trừ hai người khác đôi,
| Tìm ước chung với cỡ:
| Bảy mươi bảy vỡ rồi.
:::

Bây giờ ta đã biết ai gọi và có bao nhiêu người gọi. Nhưng nếu đi dọc các cổng trong gian của một số nguyên tố mà chỉ lắng nghe, mở, mở, đóng, mở, thì nghe như có ai đang tung đồng xu. Trong đó có trật tự nào không, và ta đi được bao lâu trước khi gặp cánh cổng đóng đầu tiên?

## Bí mật toán học

> **Các phần khác nhau.** Cho $n=p_1^{k_1}\cdots p_r^{k_r}$ với các số nguyên tố khác nhau, và $d$ nguyên tố cùng nhau với $n$. Khi ấy số nghiệm của $x^2\equiv d\pmod n$ bằng tích các số nghiệm modulo từng phần $p_i^{k_i}$.
>
> **Các phần lẻ.** Với số nguyên tố lẻ $p$ không là ước của $d$, $x^2\equiv d\pmod{p^k}$ có hai nghiệm nếu $d$ là thặng dư bậc hai modulo $p$, và vô nghiệm nếu không phải.
>
> **Các phần có 2.** Cho $d$ lẻ. Modulo $2$ có một nghiệm. Modulo $4$ có hai nghiệm nếu $d\equiv1\pmod4$, còn không thì vô nghiệm. Modulo $2^k$ với $k\ge3$ có bốn nghiệm nếu $d\equiv1\pmod8$, còn không thì vô nghiệm.
>
> **Mọi phương trình bậc hai.** Cho $p$ là số nguyên tố lẻ không là ước của $a$, và $D=b^2-4ac$. Khi ấy $ax^2+bx+c\equiv0\pmod p$ có đúng $1+\left(\frac Dp\right)$ nghiệm.
>
> **Căn và thừa số.** Nếu $x^2\equiv y^2\pmod n$ mà $x\not\equiv y$ và $x\not\equiv-y$ thì ước chung lớn nhất của $x-y$ và $n$ là một ước của $n$ khác $1$ và khác $n$.

Ký hiệu Legendre $\left(\frac Dp\right)$ bằng $1$, $-1$ hoặc $0$, và nó không phải là phân số. Dấu $\not\equiv$ nghĩa là hai số không có cùng số dư.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hai bên | Hai hàng và hai cột cắt nhau ở bốn chỗ | Đếm số người gọi modulo một tích |
| Một bên đóng | Cổng 5 của gian 77 | Thấy ngay là vô nghiệm |
| Nâng nghiệm | Năm ứng viên trên số 2, một ứng viên đúng | Đi từ $p$ lên các lũy thừa của nó |
| Số nguyên tố 2 | Bốn con dê lẻ ở cổng 1 | Cẩn thận với những cỡ chẵn |
| Bổ sung thành bình phương | Hình vuông cạnh $2x+3$ | Giải mọi phương trình bậc hai |
| Hai người gọi khác đôi | 57 − 13 = 44 và 77 có chung ước 11 | Phân tích một số ra thừa số |

## Thử nghĩ xem

1. Trong gian 35, cổng 1 có bao nhiêu người gọi? Hãy tìm họ, rồi từ hai người trong số đó suy ra một ước của $35$.
2. Trong gian 7, $x^2+x+1\equiv0$ có nghiệm không? Hãy tìm các nghiệm.
3. Trong gian 7, những người gọi được cổng 2 là $3$ và $4$. Hãy nâng $3$ lên gian 49.

::: {.answers}
**Lời giải.** 1. Bốn người: $1$, $6$, $29$ và $34$. Hai số $6$ và $1$ không đối xứng nhau, và $6-1=5$ là một ước của $35$. 2. $D=1-4=-3\equiv4$, và những người gọi được cổng 4 là $2$ và $5$. Từ $2x+1\equiv2$ ta được $x=4$, từ $2x+1\equiv5$ ta được $x=2$. 3. $(3+7t)^2=9+42t+49t^2$. Với $t=1$, ta được $100=2\cdot49+2$. Vậy người gọi là $10$.
:::

## Ghi chú lịch sử

**Tung đồng xu qua điện thoại.** Năm 1981, Manuel Blum mô tả cách hai người có thể tung đồng xu qua điện thoại dù không tin nhau. Trong câu chuyện của ông, Alice và Bob vừa ly hôn, sống ở hai thành phố và muốn quyết định xem ai được chiếc ô tô. Một người lập một số lớn từ hai số nguyên tố bí mật, và căn bậc hai modulo số ấy đóng vai đồng xu. Một căn không đối xứng với căn kia sẽ làm lộ các thừa số, nên về sau không ai lật lại đồng xu được. Tất cả chỉ an toàn chừng nào việc phân tích ra thừa số còn khó. Vẫn là bốn con dê, nhưng lần này có thêm chiếc ô tô.

*Nguồn: Manuel Blum, "Coin Flipping by Telephone: A Protocol for Solving Impossible Problems", 1981.*

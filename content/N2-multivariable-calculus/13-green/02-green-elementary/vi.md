---
title: Cong cả hai phía
form: 2
quote: "Tôi có cong đâu. Tôi chỉ ngả ra phía nước, còn cánh đồng thì ngả theo tôi."
by: "Cây liễu bên bờ suối"
---

Bà ngoại của bác trồng cỏ bao giờ cũng cắt cỏ cánh đồng này theo hướng lên phía bắc. Mùa hè bà đau lưng, người dì cắt thay, và dì đi sang phía đông. Cả hai đều ghi vào sổ nông trại xem gió chiều đã làm được gì. Người cắt cỏ chỉ để ý ngọn gió thổi ngang hông, vì gió ấy lật mũ, nên ai cũng chỉ ghi ngọn gió ấy. Bà ngoại ghi $-\frac1{12}$. Dì ghi $\frac16$. Chín năm sau đó, ngồi cùng mâm mà hai người không đưa cho nhau lọ muối.

Chiều nay bác trồng cỏ đẩy bánh xe một vòng quanh chính cánh đồng ấy, cũng ngọn gió ấy. Bánh xe báo $\frac1{12}$. Thế là trong sổ có ba con số, và bác muốn biết ngày xưa ai đúng.

## Cánh đồng bên suối

Ở đây một đơn vị dài một trăm mét. Con suối uốn cong, tại $x$ thì suối ở độ cao $x^2$ trên bản vẽ. Phía trên là hàng giậu thẳng, ở độ cao $x$. Suối và giậu gặp nhau ở hai góc nhọn $(0;\ 0)$ và $(1;\ 1)$. Gió chiều ở đây là $(xy;\ x^2)$: thổi về phía đông với sức mạnh $xy$, về phía bắc với sức mạnh $x^2$.

![Hình 1. Cánh đồng nằm giữa con suối và hàng giậu, nhìn từ trên xuống. Đường đi men theo suối lên phía đông bắc rồi dọc theo hàng giậu trở về.](figs/01-vi.svg)

Với luống bắp cải hôm trước, số ghi được sau một vòng bằng tổng của rot ở bên trong, tức là độ dốc về phía đông của phần gió thổi lên bắc, trừ đi độ dốc về phía bắc của phần gió thổi sang đông. Ở cánh đồng này rot bằng $2x-x=x$. Nhưng lý do lúc đó là các cạnh đối nhau xếp được thành cặp, mà ở đây chẳng cạnh nào đối với cạnh nào.

Cậu Oliver có cách. Định lý đã đúng cho hình chữ nhật, vậy cứ lát kín cánh đồng bằng những ô vuông là xong. Trời tối mà cậu vẫn còn đang lát.

| Cạnh của một ô | Số ô nằm trọn bên trong | Diện tích các ô | Phần của cánh đồng |
|---:|---:|---:|---:|
| 10 m | 5 | 500 m² | khoảng 30 % |
| 5 m | 38 | 950 m² | khoảng 57 % |
| 1 m | 1520 | 1520 m² | khoảng 91 % |

![Hình 2. Ô vuông cạnh năm mét. Có 38 ô nằm trọn bên trong, còn dọc theo mép toàn mẩu vụn.](figs/02-vi.svg)

Cả cánh đồng rộng khoảng $1667$ mét vuông. Ô càng nhỏ thì mẩu vụn càng ít, nhưng lúc nào cũng còn. Vả lại đường đi đâu có men theo các ô vuông, đường đi men theo con suối.

## Một bước mà thành hai

Cô bé Alice ra bờ suối và bước một bước dọc theo bờ. Chỗ ấy bờ chạy chếch về phía đông bắc. Nhưng bánh xe không hỏi bờ xiên đến đâu. Với mỗi đoạn tiến được về phía đông, bánh xe tính phần gió thổi về phía đông. Với mỗi đoạn tiến được về phía bắc, bánh xe tính phần gió thổi về phía bắc. Các ký hiệu cũng nói đúng như vậy: $P\,dx$, rồi riêng ra, $Q\,dy$. Thành thử mỗi bước xiên là hai bước, một bước sang đông và một bước lên bắc, phần gió nào trả công cho bước nấy.

![Hình 3. Một bước xiên gồm một bước sang đông và một bước lên bắc. Gió thổi về phía đông tính trên bước thứ nhất, gió thổi về phía bắc tính trên bước thứ hai.](figs/03-vi.svg)

Bây giờ tính riêng hai phần ấy cho cả vòng. Dọc theo suối ta có $y=x^2$, mỗi bước nhỏ $dx$ sang đông thì đồng thời lên bắc được $2x\,dx$. Dọc theo hàng giậu thì $y=x$, hai bước bằng nhau, nhưng ta đi theo hướng ngược lại.

| | Lượt đi, dọc suối | Lượt về, dọc giậu | Cộng lại |
|---|---:|---:|---:|
| Gió về phía đông $xy$, bước $dx$ | $\int_0^1x\cdot x^2\,dx=\frac14$ | $-\int_0^1x\cdot x\,dx=-\frac13$ | $-\frac1{12}$ |
| Gió về phía bắc $x^2$, bước $dy$ | $\int_0^1x^2\cdot2x\,dx=\frac12$ | $-\int_0^1x^2\,dx=-\frac13$ | $\frac16$ |
| Cả hai | $\frac34$ | $-\frac23$ | $\frac1{12}$ |

Cả ba con số trong sổ đều nằm ở cột cuối: của bà ngoại, của dì, và của bánh xe.

::: {.verse}
**Chín năm không đưa lọ muối**

| Bà đi lên bắc suốt ngày,
| Dì sang đông mãi, chẳng hay việc bà.
| Mỗi người nửa gió đem ra,
| Ai ngờ cộng lại mới là đủ đôi.
| Giận nhau chín cái Tết rồi,
| Bánh xe chỉ việc lăn thôi, một vòng.
:::

## Những dải cỏ của bà ngoại

Vì sao mỗi cách cắt cỏ lại ứng với một nửa? Hãy đi theo bà ngoại. Bà chia cánh đồng thành những dải hẹp chạy lên phía bắc. Dải nào cũng bắt đầu ở suối, kết thúc ở hàng giậu, và rộng bằng một bước nhỏ $dx$. Người đi vòng quanh ruộng qua đầu dưới của dải thì hướng về phía đông, qua đầu trên thì hướng về phía tây. Vậy hai đầu của một dải cũng giống hai cạnh dài của luống bắp cải: chúng thành một cặp.

Lấy dải ở $x=\frac12$. Dải này chạy từ $y=\frac14$ ở suối đến $y=\frac12$ ở hàng giậu. Gió về phía đông là $xy$, ở đầu dưới bằng $\frac18$, ở đầu trên bằng $\frac14$. Gió tăng thêm $\frac18$, mà ở đầu trên ta đi ngược gió, nên dải này góp $-\frac18\,dx$. Hai đầu dải bị xiên cũng không sao, vì phần gió này chỉ trả công cho bước sang đông, mà ở cả hai đầu, bước ấy đều là $dx$.

![Hình 4. Các dải cỏ chạy lên phía bắc của bà ngoại. Trên dải ở x = 1/2, gió về phía đông tăng từ 1/8 đến 1/4.](figs/04-vi.svg)

Dải nào của bà ngoại cũng nói một điều: lấy phần tăng của $P$ khi đi lên bắc, kèm dấu trừ. Theo định lý cơ bản của giải tích trong tập N1, phần tăng ấy là tích phân của $\frac{\partial P}{\partial y}$ dọc theo dải. Gộp mọi dải lại thì được tích phân kép, như ở Chương 10:

$$\oint_{\partial D}P\,dx=-\iint_D\frac{\partial P}{\partial y}\,dA.$$

Với ngọn gió của ta, độ dốc ấy là $x$, còn dải dài $x-x^2$. Vậy tổng bằng $-\int_0^1x(x-x^2)\,dx=-\bigl(\frac13-\frac14\bigr)=-\frac1{12}$. Đó là con số của bà.

## Những dải cỏ của người dì

Các dải của dì chạy sang phía đông, bắt đầu ở hàng giậu và kết thúc ở suối. Người đi vòng qua đầu bên phải của dải thì hướng lên bắc, qua đầu bên trái thì hướng xuống nam, và ở hai đầu, bước nhỏ $dy$ bằng nhau.

Lấy dải ở $y=\frac14$. Dải này chạy từ $x=\frac14$ ở hàng giậu đến $x=\frac12$ ở suối. Gió về phía bắc là $x^2$, ở hai đầu ấy bằng $\frac1{16}$ và $\frac14$. Gió tăng thêm $\frac3{16}$, và lần này, ở đầu gió mạnh hơn thì ta đi xuôi gió. Vì thế dấu là dấu cộng:

$$\oint_{\partial D}Q\,dy=\iint_D\frac{\partial Q}{\partial x}\,dA.$$

![Hình 5. Các dải cỏ chạy sang phía đông của người dì. Trên dải ở y = 1/4, gió về phía bắc tăng từ 1/16 đến 1/4.](figs/05-vi.svg)

Độ dốc của $Q=x^2$ về phía đông là $2x$, gấp đôi độ dốc mà bà ngoại gặp, còn cánh đồng thì vẫn thế. Vậy tổng bằng $2\cdot\frac1{12}=\frac16$. Đó là con số của dì. Cộng hai dòng lại, ta gặp lại **định lý Green**, lần này cho một cánh đồng có bờ cong. Tổng của rot, tức là của $x$, trên cả cánh đồng bằng $\frac1{12}$, đúng như bánh xe đã báo.

Cả hai người đều đúng, mỗi người đúng về một nửa ngọn gió. Bà ngoại không thể dùng các dải của mình mà tìm ra nửa của dì, vì phần gió của dì không trả công cho bước sang đông.

## Cánh đồng nào thì làm được như vậy?

Ta đã dùng hai điều. Mỗi dải lên bắc là một mảnh liền, từ mép dưới đến mép trên. Mỗi dải sang đông cũng là một mảnh liền, từ mép trái đến mép phải. Các mép có thể cong, nhưng không được nhảy. Cánh đồng nào cắt được theo cả hai hướng mà không phải nhấc lưỡi hái thì gọi là một **miền cơ bản**. Hình tròn, hình tam giác, hình chữ nhật và cánh đồng bên suối đều thuộc loại này.

![Hình 6. Ở ba cánh đồng đầu, dải nào cũng là một mảnh liền theo cả hai hướng. Ở cánh đồng hình móng ngựa, các dải lên bắc vẫn liền, nhưng nhiều dải sang đông bị đứt làm hai.](figs/06-vi.svg)

Đã có bánh xe đi vòng thì cần gì định lý nữa? Tối hôm đó bánh xe bị khóa trong kho, mà vẫn còn mảnh ruộng góc phía sau kho, hình tam giác với ba đỉnh $(0;\ 0)$, $(1;\ 0)$ và $(0;\ 1)$. Gió ở đó thật khó chịu: $(x+y^2;\ 3x+\sin y)$. Đi dọc mép thì phải tính ba tích phân, trong đó có một cái dính đến sin. Còn ở bên trong thì chỉ cần hỏi rot. Trong gió về phía đông, phần $x$ không đổi khi đi lên bắc. Trong gió về phía bắc, phần $\sin y$ không đổi khi đi sang đông. Vậy cả hai đều mất đi, chỉ còn $3-2y$. Trên tam giác này, trung bình của $y$ là $\frac13$, tức một phần ba chiều cao, còn diện tích là $\frac12$. Cả vòng bằng $\bigl(3-\frac23\bigr)\cdot\frac12=\frac76$. Bác trồng cỏ chẳng buồn đi tìm chìa khóa kho.

## Con đường đã đi

![Hình 7. Từ những mẩu vụn đến hai kiểu dải.](figs/07-vi.svg)

Trong sổ nông trại, bác trồng cỏ vẽ một dấu cộng nhỏ vào giữa con số của bà ngoại và con số của dì.

::: {.verse}
**Bước xiên**

| Suối cong thì mặc suối,
| Bước xiên tách làm đôi:
| Một phần đi lên bắc,
| Một sang đông, thế thôi.
|
| Bà cắt dải lên bắc,
| Dì cắt dải sang đông.
| Hai nửa đem cộng lại
| Bằng đúng số đi vòng.
:::

Cánh đồng tiếp theo trong danh sách có hình móng ngựa. Bà ngoại chắc sẽ cắt xong mà không nói một lời. Nhưng dải của dì thì bắt đầu ở nhánh này của móng ngựa, hết cỏ giữa chừng, rồi lại bắt đầu ở nhánh kia. Ở đó, một nửa định lý chưa có lý do. Ai giúp dì bây giờ?

## Bí mật toán học

> **Miền cơ bản:** miền $D$ viết được theo cả hai cách: $a\le x\le b$, $\varphi_1(x)\le y\le\varphi_2(x)$, và $c\le y\le d$, $\psi_1(y)\le x\le\psi_2(y)$. Bốn hàm ấy đều liên tục, còn biên là một đường khép kín ghép từ hữu hạn đoạn trơn.
>
> **Định lý Green cho miền cơ bản:** nếu $P$ và $Q$ có các đạo hàm riêng liên tục trên một tập mở chứa $D$, và ta đi dọc $\partial D$ với $D$ ở bên trái, thì $\oint_{\partial D}P\,dx+Q\,dy=\iint_D\Bigl(\dfrac{\partial Q}{\partial x}-\dfrac{\partial P}{\partial y}\Bigr)\,dA$.
>
> **Hai nửa:** các dải lên bắc cho $\oint P\,dx=-\iint\frac{\partial P}{\partial y}\,dA$. Các dải sang đông cho $\oint Q\,dy=\iint\frac{\partial Q}{\partial x}\,dA$.

Với dải tại $x$, con suối mang tên $\varphi_1(x)=x^2$, hàng giậu mang tên $\varphi_2(x)=x$. Với dải tại $y$, hàng giậu là $\psi_1(y)=y$, con suối là $\psi_2(y)=\sqrt y$. Trong lý do ở trên, ta chỉ dùng đến vị trí của mép, không dùng đến độ dốc của mép. Vì vậy định lý cũng đúng cho hình tròn, dù ở tận cùng bên trái và bên phải, mép của hình tròn dựng đứng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $P\,dx$ và $Q\,dy$ | Một bước xiên là hai bước | Tính riêng hai phần của gió |
| Các dải lên bắc | Bà ngoại, từ suối đến giậu | Nửa có $-\frac{\partial P}{\partial y}$ |
| Các dải sang đông | Người dì, từ giậu đến suối | Nửa có $+\frac{\partial Q}{\partial x}$ |
| Miền cơ bản | Không phải nhấc lưỡi hái | Biết lý do này dùng được ở đâu |
| Chọn một vế của định lý | Bánh xe bị khóa trong kho | Bỏ được những số hạng khó |

## Thử nghĩ xem

1. Với gió $(y;\ 0)$, đi dọc suối rồi về dọc giậu thì được bao nhiêu? Trong hai người, ai một mình tìm ra được cả đáp số?
2. Hãy viết hình tròn bán kính $2$ quanh $(0;\ 0)$ theo cách của bà ngoại: với mỗi $x$, $y$ chạy từ đâu đến đâu?
3. Alice đi thẳng về phía bắc dọc một hàng rào. Bánh xe tính phần nào của gió? Từ đó nói gì được về cánh đồng $0\le x\le1$, $0\le y\le x$, có hàng rào dựng đứng ở $x=1$?

::: {.answers}
**Lời giải.** 1. Độ dốc của $P=y$ về phía bắc ở đâu cũng bằng $1$, nên cả vòng bằng diện tích với dấu trừ, tức $-\frac16$. Bà ngoại một mình tìm ra được, vì không có gió về phía bắc. 2. Với $-2\le x\le2$ thì từ $y=-\sqrt{4-x^2}$ đến $y=\sqrt{4-x^2}$. Tại $x=-2$ và $x=2$, dải chỉ còn một điểm. 3. Chỉ tính phần gió thổi về phía bắc, vì $dx=0$. Vậy trong nửa của bà ngoại, hàng rào dựng đứng góp $0$, và các cặp đầu dải của bà không thiếu gì cả.
:::

## Ghi chú lịch sử

**Một chứng minh được hứa.** Năm 1846, Augustin-Louis Cauchy cho in định lý của câu chuyện này trong một bài báo ngắn, không kèm chứng minh. Ông hứa sẽ đăng chứng minh trên tạp chí riêng của mình, nhưng hình như không bao giờ đăng. Năm năm sau, Bernhard Riemann chứng minh định lý ấy trong công trình lớn đầu tiên của mình, bản luận án. Ông kẻ những đường thẳng chạy theo một hướng, xét các giá trị ở những chỗ mỗi đường cắt biên, rồi cộng trên tất cả các đường. Đó chính là những dải cỏ của người dì. Theo lời kể của Katz thì định lý trong mặt phẳng được in lần đầu nhờ Cauchy, được chứng minh lần đầu nhờ Riemann.

*Nguồn: V. J. Katz, "The History of Stokes' Theorem", Mathematics Magazine 52, 1979.*

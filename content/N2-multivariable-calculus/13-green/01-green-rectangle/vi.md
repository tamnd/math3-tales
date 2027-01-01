---
title: Bốn cạnh của luống rau
form: 2
quote: "Người ta dặn tôi nằm yên mà lớn. Chuyện phải làm tính thì chẳng ai nói trước."
by: "Một hạt bắp cải ở hàng thứ hai, kể từ cửa bếp"
---

Bác trồng cỏ có sáu thửa ruộng, một cái ao và một luống bắp cải. Luống nằm ngay cạnh cửa bếp, dài hai mét, rộng một mét, quanh luống cắm mười một tấm biển. Cả mười một tấm đều ghi CẤM GIẪM, vì hạt mới gieo hôm thứ Hai, mà hạt giống thì không ưa giày ủng. Chính bác cũng nghe lời mấy tấm biển. Từ thứ Hai đến giờ bác chưa đặt chân lên luống lần nào, kể cả để dựng lại tấm biển thứ ba đang nghiêng.

Nhưng bác đi quanh luống. Cứ sáu giờ chiều, khi gió thổi qua mái bếp, bác đẩy chiếc bánh xe đo đường đúng một vòng quanh luống, vừa đi vừa ghi xem gió giúp mình được bao nhiêu. Hết vòng, bác lại đứng ở góc lúc đầu. Bác chẳng hái được gì, vậy mà chiều nào trong sổ cũng có số $1$. Số ghi được sau khi đi hết một vòng, ta gọi tắt là **số của vòng**.

Số $1$ ấy ở đâu ra?

## Bánh xe và lá cờ

Bánh xe đếm số mét, còn lá cờ trên tay cầm cho biết gió. Cách tính giống như ở Chương 12: lấy sức gió nhân số mét, và chỉ kể phần gió thổi dọc theo đường đi. Gió mạnh $3$ thổi sau lưng suốt hai mét thì ghi $+6$. Cũng gió ấy mà thổi vào mặt thì ghi $-6$. Gió thổi ngang thì ghi $0$. Nếu dọc đường gió lúc mạnh lúc yếu, ta đi từng đoạn ngắn rồi cộng tất cả lại.

Gió nhà mình thì bác trồng cỏ thuộc lòng. Bác gọi góc tây nam của luống là $(0;\ 0)$, từ đó đi $x$ mét về phía đông và $y$ mét về phía bắc. Tại điểm $(x;\ y)$, gió chiều thổi về phía đông với sức mạnh $y^2$, đồng thời thổi về phía bắc với sức mạnh $3xy$. Gộp lại, đó là mũi tên $(y^2;\ 3xy)$. Một quy tắc cho biết ở mỗi điểm có mũi tên nào gọi là một **trường vector**. Chữ "trường" này không có học trò, mà cũng chẳng có cỏ để cắt.

| Điểm $(x;\ y)$ | Về phía đông, $y^2$ | Về phía bắc, $3xy$ |
|---|---:|---:|
| $(0;\ 0)$, góc xuất phát | 0 | 0 |
| $(1;\ \frac12)$, chính giữa luống | 0,25 | 1,5 |
| $(0;\ 1)$, góc tây bắc | 1 | 0 |
| $(2;\ 1)$, góc đông bắc | 1 | 6 |

![Hình 1. Luống bắp cải và gió chiều, nhìn từ trên xuống. Mỗi mũi tên cho biết gió ở điểm gốc của nó, vòng tròn nhỏ là chỗ không có gió. Nét xanh là đường đi, luống nằm bên tay trái. Hình chỉ vẽ ba trong số mười một tấm biển, tấm thứ ba nghiêng.](figs/01-vi.svg)

Cậu Oliver cầm lấy bánh xe. Cậu tin chắc mình biết trước kết quả. Ai đã về chỗ cũ, cậu bảo, thì gió thổi sau lưng bao nhiêu cũng thổi vào mặt bấy nhiêu, vậy đáp số phải là $0$, còn bác trồng cỏ thì chiều nào cũng tính sai đúng một chỗ. Cậu đi, giữ luống rau bên tay trái, cô bé Alice ghi sổ.

| Cạnh | Đi về phía | Gió dọc đường đi | Số mét | Ghi sổ |
|---|---|---|---:|---:|
| Nam, $y=0$ | đông | $y^2=0$ | 2 | $0$ |
| Đông, $x=2$ | bắc | $3xy=6y$, tăng đều từ 0 đến 6, trung bình là 3 | 1 | $+3$ |
| Bắc, $y=1$ | tây | $y^2=1$, thổi vào mặt | 2 | $-2$ |
| Tây, $x=0$ | nam | $3xy=0$ | 1 | $0$ |

Cộng lại: $0+3-2+0=1$. Oliver lắc lắc bánh xe rồi đi lại lần nữa, lần này theo chiều kia. Bây giờ gió sau lưng hóa thành gió tạt vào mặt, dấu nào cũng đổi, và cậu được $-1$. Vậy trước khi tính phải thống nhất đi theo chiều nào. Quy ước của nông trại, và của cả toán học, là: **ruộng ở bên tay trái.** Đi như thế là ngược chiều kim đồng hồ, trong sách gọi là *định hướng dương*.

![Hình 2. Con số trong sổ thay đổi dọc đường đi. Cạnh bắc lấy lại hai trong số ba đơn vị mà cạnh đông đã cho.](figs/02-vi.svg)

## Giữa hai cạnh đối nhau có gì

Alice không nhìn vào tổng. Cô xếp hai cạnh đối nhau vào một cặp. Cạnh nam đi về phía đông, cạnh bắc đi về phía tây. Nếu gió ở hai cạnh giống hệt nhau thì cạnh này lấy bao nhiêu, cạnh kia trả bấy nhiêu. Sở dĩ còn dư là vì gió ở hai cạnh khác nhau. Mà từ cạnh nam sang cạnh bắc, gió chỉ có thể đổi dần ở quãng giữa, trên mặt luống.

Xét cặp đông và tây trước, đi theo một hàng từ tây sang đông. Ở cạnh tây, gió thổi về phía bắc có sức mạnh $0$. Cứ thêm một mét về phía đông, sức mạnh $3xy$ lại tăng thêm $3y$. Trên hàng $y=\frac12$, mỗi mét tăng $1{,}5$: lúc đầu là $0$, sau một mét là $1{,}5$, sau hai mét là $3$. Cạnh đông hơn cạnh tây bao nhiêu thì bằng tổng của mọi phần tăng nhỏ ấy. Đó là định lý cơ bản của giải tích trong tập N1: cộng mọi thay đổi nhỏ dọc một đoạn thẳng thì được hiệu giữa hai đầu. Hàng nào cũng vậy, mỗi hàng có $y$ của mình: cứ sang đông một mét, gió tăng thêm $3y$. Bây giờ xếp mọi hàng cạnh nhau. Đầu các hàng chính là cạnh đông và cạnh tây, nên cặp cạnh này góp vào đúng bằng tổng của $3y$ trên cả luống. Trên luống, $y$ có trung bình là $\frac12$, diện tích là $2$, nên được $3\cdot\frac12\cdot2=3$.

![Hình 3. Hai hàng của luống rau. Gió thổi về phía bắc mạnh dần từ cạnh tây sang cạnh đông, ở hàng trên mạnh lên nhanh hơn.](figs/03-vi.svg)

Giờ đến cặp nam và bắc. Gió thổi về phía đông là $y^2$, ở cạnh nam bằng $0$, ở cạnh bắc bằng $1$. Tại độ cao $y$ trên bản vẽ, đi lên bắc thì gió tăng với tốc độ $2y$ mỗi mét. Tổng của $2y$ trên cả luống là $2\cdot\frac12\cdot2=2$. Nhưng cạnh bắc, nơi gió đã mạnh lên, lại là cạnh đi ngược gió. Vì vậy phần tăng này mang dấu trừ: $-2$.

Gộp hai cặp lại. Tại mỗi điểm của luống có một số $3y-2y=y$, và tổng của các số ấy trên cả luống là $\frac12\cdot2=1$. Đó chính là số $1$ của bác trồng cỏ. Mỗi chỗ trong luống góp một chút, mà chẳng ai phải đặt chân vào.

![Hình 4. Chia luống thành tám ô vuông cạnh nửa mét. Trong mỗi ô ghi diện tích ô nhân với trung bình của y trong ô. Tám số cộng lại bằng 1.](figs/04-vi.svg)

Tám ô vuông còn cho thấy một điều. Ba phần tư của số $1$ là do nửa phía bắc góp vào. Đi một vòng thì không biết được chuyện đó, vì mép luống chỉ cho biết tổng.

::: {.verse}
**Tấm biển thứ mười hai**

| Cấm người, cấm vịt, cấm mèo,
| Đi quanh thì được, mang theo bút chì.
| Gió qua mặt luống thêm gì,
| Bốn bên cộng lại tức thì hiện ra.
| Hỏi riêng hạt ở hàng ba
| Thì xin miễn đáp: mép mà biết đâu!
:::

## Con số của từng điểm

Cách tính ở luống rau dùng được cho mọi hình chữ nhật $R$ và mọi ngọn gió $(P;\ Q)$, miễn là hai phần của gió không có chỗ nhảy, và các độ dốc của chúng cũng vậy. $P$ là phần thổi về phía đông, $Q$ là phần thổi về phía bắc. Chọn một điểm rồi hỏi ngay tại đó: đi về phía đông thì $Q$ tăng nhanh bao nhiêu, đi về phía bắc thì $P$ tăng nhanh bao nhiêu? Lấy độ dốc thứ nhất trừ độ dốc thứ hai,

$$\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y},$$

ta được một số gọi là **rot** của gió tại điểm ấy (sách tiếng Anh viết là curl). Trong không gian, rot là một vector. Ở mặt phẳng chỉ còn một thành phần, nên rot là một số. Với gió chiều, rot bằng $y$: ở giữa luống là $\frac12$, ở mép bắc là $1$, ở mép nam là $0$. Đến đây, rot mới chỉ là con số ghi trên từng ô. Ở điểm có rot lớn thì mắt ta thấy gì, hai cọng rơm và một cái ghim sẽ cho biết ở Chương 13.6.

Nếu luống chạy từ $x=a$ đến $x=b$ và từ $y=c$ đến $y=d$ thì hai cặp cạnh viết thành

$$\begin{gathered}\text{đông và tây: }\int_c^d\bigl(Q(b;\,y)-Q(a;\,y)\bigr)\,dy=\int_c^d\!\!\int_a^b\frac{\partial Q}{\partial x}\,dx\,dy,\\[4pt]\text{nam và bắc: }\int_a^b\bigl(P(x;\,c)-P(x;\,d)\bigr)\,dx=-\int_a^b\!\!\int_c^d\frac{\partial P}{\partial y}\,dy\,dx.\end{gathered}$$

Dòng đầu cộng theo hàng trước, dòng sau cộng theo cột trước. Theo định lý Fubini ở Chương 10, nếu các độ dốc không có chỗ nhảy thì cộng theo thứ tự nào cũng ra tích phân kép. Vì thế ta mới đòi các độ dốc không có chỗ nhảy. Cộng hai dòng lại, ta có **định lý Green** cho hình chữ nhật, nhiều sách gọi là *công thức Green*:

$$\oint_{\partial R}P\,dx+Q\,dy=\iint_R\Bigl(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\Bigr)\,dA.$$

Vế trái là số của vòng, trong sách gọi là *tích phân đường* (loại hai) dọc theo $\partial R$. Vòng tròn nhỏ trên dấu tích phân báo rằng đường đi khép kín. Một bước $dx$ về phía đông mang dấu cộng, về phía tây mang dấu trừ. Một bước $dy$ về phía bắc mang dấu cộng, về phía nam mang dấu trừ. Còn chữ $\partial$ ở đây có hai nghĩa. Trong $\frac{\partial Q}{\partial x}$, chữ ấy chỉ độ dốc theo một hướng, tức đạo hàm riêng. Trong $\partial R$, đó là biên của $R$, đi sao cho $R$ nằm bên trái.

## Ba ngọn gió, một luống rau

Định lý này dùng từ vế nào cũng được. Dưới đây là ba ngọn gió trên cùng một luống rộng hai mét vuông, phần biên và phần bên trong tính riêng.

| Gió | Nam, đông, bắc, tây | Số của vòng | Rot | Tổng của rot trên luống |
|---|---|---:|---:|---:|
| $(y;\ x)$ | 0; 2; −2; 0 | 0 | $1-1=0$ | 0 |
| $(-y;\ x)$ | 0; 2; 2; 0 | 4 | $1-(-1)=2$ | $2\cdot2=4$ |
| $(y^2;\ 3xy)$ | 0; 3; −2; 0 | 1 | $3y-2y=y$ | $\frac12\cdot2=1$ |

![Hình 5. Ba ngọn gió trên cùng một luống. Với ngọn gió thứ nhất thì Oliver đúng. Ngọn gió thứ hai xoay như một cái đĩa.](figs/05-vi.svg)

Ngọn gió thứ nhất đúng là loại Oliver nghĩ đến. Các mũi tên của nó chỉ hướng lên dốc trên quả đồi có độ cao $xy$, mà với một quả đồi thì Chương 12 đã cho thấy vòng nào cũng bằng $0$: ta về đúng độ cao lúc đầu. Bây giờ ta thấy lại điều ấy từ bên trong, vì với loại gió này, hai độ dốc bằng nhau ở mọi điểm. Ngọn gió thứ hai xoay quanh góc $(0;\ 0)$ như một cái đĩa. Rot của nó ở đâu cũng bằng $2$, nên luống nào cũng cho ra hai lần diện tích của mình.

Cái lợi của định lý nằm ở đó. Nếu không ai được vào trong, đi ngoài mép cũng đủ biết tổng. Nếu đi ngoài mép thì rắc rối mà bên trong lại đơn giản, ta cứ cộng bên trong và ngồi yên trong bếp.

## Con đường đã đi

![Hình 6. Từ một vòng đi quanh đến tổng ở bên trong.](figs/06-vi.svg)

Chiều hôm ấy, bên cạnh số $1$, bác trồng cỏ ghi thêm con số thứ hai. Hai số giống hệt nhau.

::: {.verse}
**Quyển sổ cạnh cửa bếp**

| Ba, cạnh đông đem biếu,
| Hai, cạnh bắc lấy đi.
| Một, còn nguyên trong sổ,
| Của luống rau, chứ gì.
|
| Muốn biết tổng trong luống
| Chẳng cần cuốc, cần cày.
| Cứ giữ luống bên trái,
| Đi giáp vòng, biết ngay.
:::

Rồi bác nhìn qua hàng giậu. Thửa ruộng cỏ đầu tiên của bác nằm dọc con suối. Thửa ấy có một cạnh thẳng, còn cạnh kia uốn theo dòng nước, chẳng cạnh nào đối với cạnh nào. Ruộng không có cạnh đối thì biết xếp cặp làm sao?

## Bí mật toán học

> **Định hướng dương:** đi dọc biên $\partial R$ sao cho $R$ ở bên trái, tức là ngược chiều kim đồng hồ. Đi theo chiều kia thì tổng đổi dấu.
>
> **Rot:** với $\mathbf F=(P;\ Q)$, rot tại mỗi điểm là số $\operatorname{rot}\mathbf F=\dfrac{\partial Q}{\partial x}-\dfrac{\partial P}{\partial y}$.
>
> **Định lý Green cho hình chữ nhật:** nếu $P$ và $Q$ có các đạo hàm riêng liên tục trên một tập mở chứa $R=[a;\,b]\times[c;\,d]$ thì $\oint_{\partial R}P\,dx+Q\,dy=\iint_R\operatorname{rot}\mathbf F\,dA$.
>
> **Hai trường hợp:** nếu $\mathbf F$ là gradient và có các độ dốc liên tục thì cả hai vế bằng $0$. Nếu $\operatorname{rot}\mathbf F=2$ ở mọi điểm thì số của vòng bằng hai lần diện tích.

"Liên tục" là cách nói trong sách của "không có chỗ nhảy", còn đạo hàm riêng là độ dốc theo hướng của một trục. Ký hiệu $\iint_R\dots\,dA$ là tổng theo diện tích: chia $R$ thành các ô nhỏ, nhân giá trị ở mỗi ô với diện tích của ô, cộng lại, rồi chia ô nhỏ mãi.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ruộng ở bên trái | Bánh xe lăn ngược chiều kim đồng hồ | Biết dấu trước khi tính |
| Hai cạnh đối nhau | Hai đoạn đi ngược hướng nhau | Thấy rằng chỉ còn lại phần thay đổi |
| $\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}$ | Con số ghi trên từng ô | Hỏi xem một điểm góp gì cho số của vòng |
| $\oint_{\partial R}=\iint_R$ | Số $1$ trong sổ của bác trồng cỏ | Chọn vế dễ tính hơn |
| Biết tổng, không biết chỗ | Ba phần tư nằm ở nửa phía bắc | Đừng đoán quá nhiều từ mép luống |

## Thử nghĩ xem

1. Một luống chạy từ $x=0$ đến $x=1$ và từ $y=0$ đến $y=3$. Gió là $(xy;\ x^2)$. Tính số của vòng từ bốn cạnh, rồi tính lại từ bên trong.
2. Nếu bác trồng cỏ đi hai vòng quanh luống bắp cải, luống ở bên trái, thì trong sổ ghi số mấy? Còn nếu đi một vòng mà luống ở bên phải?
3. Một vòng cho kết quả $0$. Có chắc là rot bằng $0$ ở mọi điểm của luống không? Hãy thử gió $(0;\ x^2)$ với luống từ $x=-1$ đến $x=1$ và từ $y=0$ đến $y=1$.

::: {.answers}
**Lời giải.** 1. Nam $0$, đông $1\cdot3=3$, bắc $-3\cdot\frac12=-\frac32$, tây $0$, cộng lại được $\frac32$. Ở bên trong, rot bằng $2x-x=x$, trung bình là $\frac12$, diện tích là $3$, cũng được $\frac32$. 2. Hai vòng thì được $2$. Nếu luống ở bên phải thì được $-1$. 3. Không. Cạnh đông cho $+1$, cạnh tây cho $-1$, nên số của vòng bằng $0$. Nhưng rot là $2x$: dương ở nửa phía đông, âm ở nửa phía tây, chỉ bằng $0$ trên đường chính giữa.
:::

## Ghi chú lịch sử

**Người thợ xay và năm mươi mốt độc giả.** George Green làm việc trong cối xay gió của cha ở gần Nottingham, nước Anh. Hồi nhỏ ông chỉ đi học được bốn học kỳ. Ông tự học toán trên tầng cao nhất của cối xay, và năm 1828 ông cho in một bài luận về điện và từ. Có $51$ người đặt mua, mỗi người trả bảy shilling sáu xu. Trong bài luận, ông so sánh một tổng trên cả khối với một tổng trên lớp vỏ của khối. Còn định lý cho hình phẳng mang tên ông ngày nay thì không có trong đó. Nhà sử học Victor Katz viết rằng từ công thức của Green chỉ cần tính thêm vài bước là ra, nhưng không có bằng chứng nào cho thấy chính Green từng làm việc ấy.

*Nguồn: J. J. O'Connor và E. F. Robertson, "George Green", MacTutor; V. J. Katz, "The History of Stokes' Theorem", Mathematics Magazine 52, 1979.*

---
title: Cạnh của khu vườn vuông
form: 2
quote: "Tôi chẳng có ác cảm gì với toán học. Tôi chỉ xin chừa lại một ít."
by: "Con dê sau nhà đò"
---

Sau nhà đò có một con dê có hợp đồng hẳn hoi. Bà Fenoth, người lái đò, viết tờ hợp đồng ấy trong một lúc mủi lòng, vỏn vẹn một dòng: cỏ thừa bao nhiêu thì về phần dê.

Nay bà có hai vạt cỏ hình vuông, mỗi vạt cạnh $10$ mét, và bà muốn gộp thành một khu vườn vuông duy nhất. Cỏ phải dùng cho hết. Bà sẽ xắn cỏ thành từng dải, từng mảnh, cần vụn đến đâu cũng được, rồi lát lại bên trong một hàng rào vuông. Để làm hàng rào, bà có một sợi dây mẫu của xưởng bện. Nó nằm chung thùng với sợi dây đò mới: một sợi mảnh, cùng loại, giống sợi lớn từng vạch một, chỉ nhỏ hơn. Trên sợi lớn, số $1$ nằm ở mét thứ $100$, còn trên sợi mảnh thì ở mét thứ $10$. Bà sẽ cắt một khúc làm cạnh đầu tiên của hàng rào, rồi lấy khúc ấy đo ba cạnh kia. Bà chỉ cần biết phải cắt ở vạch nào.

Oliver bảo chuyện này dễ. Con dê nghe câu ấy nhiều lần rồi, nên tìm bóng râm nằm xuống chờ. Vườn xong thì mới tính phần của nó.

## Phần của con dê

Ta lấy $10$ mét làm đơn vị độ dài. Khi đó mỗi vạt có diện tích $1$, và khu vườn phải có diện tích $2$. Nếu cạnh vườn là $s$ thì diện tích là $s\cdot s=s^2$. Vậy cần một cạnh có $s^2=2$.

Oliver bắt đầu với $1{,}4$, vì bình phương của nó là $1{,}96$, gần đúng rồi còn gì. Hai bạn đóng bốn cái cọc đánh dấu khu vườn, và như thế sẽ thừa bốn mét vuông cỏ. Con dê có vẻ hài lòng. Rồi Oliver sửa số của mình cho tốt hơn, và dời cọc.

| Cạnh hàng rào | Diện tích vườn | Phần thừa cho dê |
|---:|---:|---|
| 1,4 | 1,96 | 4 mét vuông |
| 1,41 | 1,9881 | 1,19 mét vuông |
| 1,414 | 1,999396 | khoảng 6 đềximét vuông, bằng cái đĩa ăn cơm |
| 1,4142 | 1,99996164 | khoảng 38 xentimét vuông, bằng một chiếc bánh quy |

![Hình 1. Hai vạt cỏ và một khu vườn. Hàng rào càng chuẩn thì dê càng được ít, và với hàng rào nào trong số này dê cũng còn có phần.](figs/01-vi.svg)

"Thêm một chữ số nữa," Oliver nói, "là nó nhịn đói." Nhưng cậu có viết thêm chữ số đến mùa đông cũng không xong. Một số như $1{,}4142$ là phân số, mà không phân số nào có bình phương bằng $2$. Dùng những số ấy thì lúc nào cũng còn phần cho dê, dù chỉ một nhúm.

Cũng có thể khôn khéo hơn: cắt mỗi vạt theo đường chéo, bốn hình tam giác ghép lại thành một hình vuông, không thừa cọng nào. Vườn thì có đấy, nhưng bà Fenoth hỏi một cái vạch. Vả lại với ba vạt thì mẹo này không dùng được.

Nhưng sợi dây mảnh còn một vạch nữa, và ở sợi lớn thì ai cũng biết vạch ấy rồi: hôm trước then cửa đã sập đúng vào đó. Xưởng bện đặt vạch ấy theo quy tắc thứ mười hai của nhà đò, tức là tiên đề về tính đầy đủ. Hãy lấy mọi số lớn hơn $0$ có bình phương bé hơn $2$. Gọi $s$ là điểm đầu tiên mà không số nào trong đám ấy vượt qua, nói cách khác, $s$ là cận trên đúng của chúng. Đó có phải cạnh khu vườn không? Nghe thì có lý. Nhưng quy tắc chỉ nói rằng có một điểm như vậy. Còn $s^2$ bằng bao nhiêu thì quy tắc không nói một lời.

Nếu $s$ lớn hơn $0$ và $s^2=2$ thì $s$ được gọi là **căn bậc hai** của $2$, viết là $\sqrt2$. Sách ở trường gọi cho đủ là *căn bậc hai số học*, vì còn một số âm nữa cũng có bình phương bằng $2$. Lúc này đó mới là một cái tên chưa có chủ.

Từ đây trở đi có một điều ta dùng nhiều lần: hàng rào dài hơn thì vườn rộng hơn. Nếu $c$ lớn hơn $0$ và $d$ lớn hơn $c$ thì $d^2$ lớn hơn $c^2$.

Với $s^2$ có ba khả năng: bé hơn $2$, lớn hơn $2$, hoặc bằng $2$. Con dê mong khả năng thứ nhất.

## Nếu hàng rào ngắn quá

Lấy một hàng rào ngắn quá, cạnh của nó là $c$. Khi đó $c^2$ bé hơn $2$, và cỏ còn thừa. Alice bảo rằng đã thừa thì có thể nới hàng rào ra một chút mà vẫn thừa. Ta xem thử với $c=1{,}4$, khi còn thừa $0{,}04$.

Nới hàng rào thêm một đoạn ngắn $h$ thì khu vườn rộng thêm hai dải và một góc nhỏ. Mỗi dải có diện tích $c\cdot h$, còn góc có diện tích $h\cdot h$.

![Hình 2. Khu vườn nới thêm h ở hai phía. Nó được thêm hai dải và một góc nhỏ.](figs/02-vi.svg)

$$(c+h)^2-c^2=2ch+h^2=(2c+h)\,h$$

Nới được bao nhiêu mà vẫn đủ cỏ? Cạnh $c$ bé hơn $2$, vì cạnh từ $2$ trở lên thì bình phương đã từ $4$ trở lên. Còn $h$ thì sẽ bé hơn $1$. Vậy $2c+h$ bé hơn $5$, và khu vườn rộng thêm chưa tới $5h$. Ta lấy $h$ bằng một phần năm phần cỏ thừa. Ở đây là $0{,}04:5=0{,}008$. Hàng rào mới có cạnh $1{,}408$, và

$$1{,}408^2=1{,}982464<2.$$

Được rồi, mà lần nào cũng được theo đúng cách ấy: một phần năm phần thừa, lấy năm lần, thì bằng cả phần thừa, còn khu vườn rộng thêm ít hơn thế.

Nhưng hãy nhìn lại việc ta vừa làm. Số $1{,}408$ có bình phương bé hơn $2$, và nó nằm xa hơn $1{,}4$. Vậy $1{,}4$ đã bị vượt qua. Số $c$ nào có $c^2<2$ cũng bị vượt qua theo cách ấy. Còn vạch $s$ của ta thì không ai trong đám ấy vượt qua. Vậy $s$ không phải là một số $c$ như thế, và $s^2$ không bé hơn $2$.

Con dê ngẩng đầu lên.

## Nếu hàng rào dài quá

Bây giờ lấy một hàng rào dài quá. Cạnh $c$ của nó có $c^2$ lớn hơn $2$, nên thiếu cỏ, và có chỗ còn trơ đất. Ta chỉ cần xét những cạnh không quá $2$, vì $s$ của ta không quá $2$. Lấy $c=1{,}5$. Diện tích là $2{,}25$, thiếu $0{,}25$. Lần này ta rút hàng rào ngắn đi một đoạn $h$. Khu vườn mất hai dải diện tích $c\cdot h$, hai dải ấy chồng lên nhau ở góc, nên phần mất đi ít hơn $2ch$. Vì $c$ không quá $2$, phần ấy không quá $4h$.

![Hình 3. Khu vườn thu lại h ở hai phía. Hai dải chồng lên nhau ở góc, nên phần mất đi ít hơn 2ch.](figs/03-vi.svg)

Ta lấy $h$ bằng một phần tư phần còn thiếu. Ở đây là $0{,}25:4=0{,}0625$. Hàng rào mới có cạnh $1{,}4375$, và bình phương của nó khoảng $2{,}066$, vẫn lớn hơn $2$. Số nào vượt qua $1{,}4375$ thì bình phương còn lớn hơn nữa. Vậy mọi số có bình phương bé hơn $2$ đều dừng trước $1{,}4375$. Thế thì $1{,}5$ đâu phải điểm *đầu tiên* mà chúng không vượt qua. Lùi lại vẫn còn điểm khác.

Số $c$ nào có $c^2>2$ cũng còn lùi được theo cách ấy. Nhưng $s$ của ta là điểm đầu tiên, không lùi được nữa. Vậy $s^2$ không lớn hơn $2$.

Không bé hơn, cũng không lớn hơn, thì chỉ còn một khả năng.

$$s^2=2$$

Định nghĩa cận trên đúng có hai vế, và vế nào cũng được việc. "Không ai vượt qua" loại đi những hàng rào quá ngắn. "Điểm đầu tiên" loại đi những hàng rào quá dài.

Bà Fenoth cắt sợi dây mảnh ở vạch ấy rồi dựng hàng rào. Hai bạn lát cỏ, và không thừa một cọng, cũng không hở một khe.

Oliver đi quanh vườn hai vòng. Cậu bảo vạch trên sợi mảnh cũng là vạch trên sợi lớn, chỉ nhỏ đi mười lần. Vậy điểm mà then cửa sập vào hôm trước có bình phương bằng $2$, và đó chính là cánh cổng. Không còn phải nói "có lẽ" nữa.

Phần của dê thành ra chẳng có gì. Nó đón nhận chuyện ấy thế nào, xin để người chứng kiến kể lại.

::: {.verse}
**Phần cỏ của dê**

| Thứ Hai cỏ hãy còn thừa,
| Dê nằm tính sẵn bữa trưa ngon lành.
| Thứ Ba cọc nhích thật nhanh,
| Phần thừa còn lại bằng khoanh bánh mì.
| Thứ Tư đo kỹ, còn chi?
| Một nhành cỏ gãy, khô đi nửa rồi.
| Thứ Năm, Alice mỉm cười:
| Vườn vừa khít cỏ, chẳng rơi cọng nào.
| Dê nhìn, dê chẳng kêu gào,
| Chứng minh để đấy, gió vào lật trang.
| Sáng sau tìm khắp nhà ngang,
| Chỉ còn mấy vụn giấy vàng dưới sân.
:::

![Hình 4. Đường cong của các bình phương. Những số có bình phương bé hơn 2 dừng lại trước một điểm, và ở đó đường cong cao đúng 2.](figs/04-vi.svg)

## Ba vạt cỏ và một hộp trà

May thay, chứng minh thì viết lại được, và lúc viết lại mới thấy rằng số $2$ chẳng đóng vai gì đặc biệt. Ba vạt cỏ cần một cạnh có bình phương bằng $3$. Hãy lấy các số có bình phương bé hơn $3$, đến điểm đầu tiên mà không số nào vượt qua, rồi dùng các dải cỏ để chỉ ra rằng bình phương ở đó không thể bé quá, cũng không thể lớn quá. Với số $x$ lớn hơn $0$ bất kỳ cũng làm được như thế.

Với cái hộp cũng vậy. Bà Fenoth có một hộp trà hình lập phương, và bà muốn một hộp lập phương đựng được gấp đôi. Cạnh dài gấp đôi thì đựng gấp tám, quá nhiều. Bà cần một cạnh có $s\cdot s\cdot s=s^3=2$. Hình lập phương cạnh $c$ nới thêm $h$ thì được thêm ba tấm, ba thanh và một viên nhỏ, cộng lại là $3c^2h+3ch^2+h^3$. Với $c$ không quá $2$ và $h$ bé hơn $1$, tổng ấy bé hơn $12h+6h+h=19h$. Vậy thay một phần năm bằng một phần mười chín phần thừa thì nửa đầu của chứng minh vẫn chạy như cũ. Còn khi hộp to quá thì ta bớt một phần mười hai phần thiếu.

![Hình 5. Hình lập phương nới thêm h thì được thêm ba tấm, ba thanh và một viên nhỏ.](figs/05-vi.svg)

Vậy có **căn bậc ba** của $2$, khoảng $1{,}26$, và với mỗi số nguyên dương $n$ có **căn bậc $n$**. Cây đàn piano cần căn bậc mười hai. Từ phím này sang phím kế bên, người lên dây đàn cho tần số tăng theo cùng một hệ số, và sau mười hai phím thì tần số phải gấp đôi. Hệ số ấy là số có lũy thừa bậc mười hai bằng $2$, khoảng $1{,}0595$.

Một số có thể có hai căn khác nhau không? Hai khu vườn có cạnh khác nhau thì diện tích khác nhau, vì hàng rào dài hơn thì vườn rộng hơn. Vậy chỉ có đúng một căn dương. Số $-\sqrt2$ cũng có bình phương bằng $2$, nhưng hàng rào dài chừng ấy thì chẳng ai bán, và ký hiệu $\sqrt2$ lúc nào cũng chỉ số dương.

Thế có phải căn bao giờ cũng bé hơn số ban đầu không? Oliver nghĩ là phải, vì $\sqrt9=3$ và $\sqrt4=2$. Bạn thử với một phần tư vạt cỏ xem.

| Số | 4 | 2 | 1 | 1/4 | 0,01 |
|---|---:|---:|---:|---:|---:|
| Căn bậc hai | 2 | khoảng 1,414 | 1 | 1/2 | 0,1 |

Hình vuông diện tích $\frac14$ có cạnh $\frac12$, mà $\frac12$ thì lớn hơn. Với số dương bé hơn $1$ thì căn lại lớn hơn số ban đầu.

![Hình 6. Từ mỗi số có một mũi tên chỉ tới căn bậc hai của số ấy. Mũi tên nào cũng hướng về số 1.](figs/06-vi.svg)

## Nhưng nó ở đâu?

Bà Fenoth còn cầm cái kéo trong tay. Bà cắt được là vì vạch nằm sẵn đó. Nhưng một người bạn ở bến thứ ba cũng muốn có khu vườn như thế, mà cái vạch thì không gửi thư được. "Thế là bao nhiêu mét?" bà hỏi. Chứng minh im lặng. Nó nói rằng số ấy có, và không cho lấy một chữ số.

Muốn có chữ số thì có một cách mộc mạc, gọi là **chia đôi**. Cạnh vườn nằm giữa $1$ và $2$, vì $1^2<2$ và $2^2>2$. Thử điểm giữa, $1{,}5$. Bình phương của nó lớn hơn $2$, vậy cạnh nằm giữa $1$ và $1{,}5$. Lại thử điểm giữa.

| Bước | Ngắn quá | Dài quá | Khoảng cách |
|---:|---:|---:|---:|
| 0 | 1 | 2 | 1 |
| 1 | 1 | 1,5 | 1/2 |
| 2 | 1,25 | 1,5 | 1/4 |
| 3 | 1,375 | 1,5 | 1/8 |
| 7 | khoảng 1,4141 | khoảng 1,4219 | 1/128 |

![Hình 7. Chia đôi. Ở mỗi hàng, cạnh khu vườn nằm trong khúc đậm, và khúc sau dài bằng nửa khúc trước.](figs/07-vi.svg)

Sau mười bước, ở khu vườn thật hai đầu cách nhau chưa tới một xentimét, sau hai mươi bước thì chưa tới một phần trăm milimét. Chẳng con dê nào sống nổi bằng chừng ấy. Chứng minh và cách chia đôi có ích theo hai kiểu khác nhau. Chứng minh cho biết có một thứ để mà tìm, còn cách chia đôi thì tìm ra bao nhiêu chữ số cũng được, miễn là bạn đủ kiên nhẫn.

## Con đường đã đi

![Hình 8. Từ nhúm cỏ thừa đến căn của mọi số dương.](figs/08-vi.svg)

Lá thư gửi bến thứ ba viết: "14,142 mét, và một con dê, nếu bên ấy có." Trước khi dán thư, Alice viết thêm mấy dòng cho người bạn ấy, nghe đâu là người thích việc gì cũng phải ngã ngũ:

::: {.verse}
**Không hơn, không kém**

| Bé quá thì phía trước
| Còn có người vượt qua.
| Lớn quá thì lùi lại,
| Cả bọn vẫn sau ta.
|
| Không bé, cũng không lớn,
| Thì bằng, chứ còn sao?
| Căn hai đứng ở đó,
| Chẳng thừa ngọn cỏ nào.
:::

Alice cứ nhìn mãi hình vẽ cách chia đôi. Khúc sau nằm trong khúc trước, và ngắn đi một nửa. Ta đã biết trước rằng $\sqrt2$ nằm trong tất cả các khúc ấy. Nhưng giả sử có người đưa cho bạn những khúc như thế, khúc nọ lồng trong khúc kia, không có khúc cuối, mà không cho biết chúng đang khép lại quanh cái gì. Liệu có phải lúc nào cũng có một thứ nằm trong tất cả các khúc ấy không?

## Bí mật toán học

> **Định lý.** Cho số thực $x>0$ và số nguyên dương $n$. Khi đó có đúng một số thực $y>0$ sao cho $y^n=x$. Số ấy gọi là **căn bậc $n$** (số học) của $x$, viết là $\sqrt[n]{x}$, với $n=2$ thì viết gọn là $\sqrt x$.
>
> **Nó ở đâu.** $y=\sup A$, trong đó $A$ là tập các số $t>0$ có $t^n<x$.
>
> **Vì sao.** Nếu $y^n<x$ thì $(y+h)^n<x$ với một $h>0$ đủ nhỏ, nên $y$ không phải là cận trên của $A$. Nếu $y^n>x$ thì với một $h>0$ đủ nhỏ, số $y-h$ cũng là cận trên của $A$, nên $y$ không phải là cận trên bé nhất. Vậy $y^n=x$.
>
> **Chia đôi.** Nếu $a^n<x\le b^n$ với $0\le a<b$, đặt $m=\frac{a+b}2$. Giữ $[m;b]$ nếu $m^n<x$, còn không thì giữ $[a;m]$. Sau $k$ bước, ta biết căn với sai số không quá $\frac{b-a}{2^k}$.

Cách đọc các ký hiệu: $y^n$ là $y\cdot y\cdots y$ với $n$ thừa số. $[a;b]$ là đoạn trên trục số từ $a$ đến $b$, kể cả hai đầu. Ký hiệu $\sup$ là cận trên đúng.

Các dải cỏ, các tấm và các thanh đều nằm trong một bất đẳng thức. Với $0\le a<b$ ta có

$$b^n-a^n\le n\,b^{n-1}(b-a).$$

Bất đẳng thức này nói rằng lũy thừa tăng nhiều nhất gấp $n\,b^{n-1}$ lần phần tăng của cạnh. Với $n=2$ thì đó là $b^2-a^2=(b+a)(b-a)\le2b(b-a)$, tức là hai dải cỏ. Với $n=3$ thì trong ngoặc là $b^2+ba+a^2$, có ba số hạng, và không số hạng nào lớn hơn $b^2$. Nói chung trong ngoặc có $n$ số hạng $b^{n-1}$, $b^{n-2}a$, cứ thế cho đến $a^{n-1}$, và không số hạng nào lớn hơn $b^{n-1}$. Để dùng được tiên đề, ta còn phải biết $A$ không rỗng và có cận trên. Tập $A$ chứa số $\frac{x}{1+x}$ và không vượt qua $1+x$.

Vậy $\sqrt2$ là một số thực, và không phải là phân số. Tập các số thực chứa nhiều hơn các phân số.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| $\sqrt2=\sup A$ | Hàng rào đầu tiên không quá ngắn | Chứng minh rằng căn có thật |
| Không thể bé quá | Nới thêm một phần năm phần thừa mà cỏ vẫn còn | Dùng tính chất "không ai vượt qua" |
| Không thể lớn quá | Rút bớt một phần tư phần thiếu | Dùng tính chất "điểm đầu tiên" |
| Căn của số bé hơn $1$ | Một phần tư vạt có cạnh bằng nửa cạnh vạt | Đừng vội tin chữ "bé hơn" |
| Chia đôi | Khúc nọ lồng trong khúc kia | Tìm chữ số |

## Thử nghĩ xem

1. Một khu vườn có cạnh $1{,}2$, còn diện tích cần có là $1{,}5$. Thừa bao nhiêu cỏ? Hãy nới hàng rào thêm một phần năm phần thừa rồi kiểm tra rằng vẫn còn ngắn.
2. Làm hai bước chia đôi cho $\sqrt3$, bắt đầu từ $1$ và $2$.
3. Với những số $x\ge0$ nào thì $\sqrt x$ bằng $x$?

::: {.answers}
**Lời giải.** 1. $1{,}2^2=1{,}44$, nên thừa $0{,}06$. Một phần năm của $0{,}06$ là $0{,}012$, và $1{,}212^2=1{,}468944$, bé hơn $1{,}5$. 2. $1{,}5^2=2{,}25<3$, nên giữ $1{,}5$ và $2$. Rồi $1{,}75^2=3{,}0625>3$, nên giữ $1{,}5$ và $1{,}75$. 3. Chỉ có $0$ và $1$. Nếu $x>0$ và $\sqrt x=x$ thì $x=x^2$, chia hai vế cho $x$ được $x=1$.
:::

## Ghi chú lịch sử

**Không số nào là vô lý.** Căn bậc hai của tám từng mang tiếng xấu. Năm 1585, trong cuốn L'Arithmétique, Simon Stevin phàn nàn rằng các tác giả gọi những số như thế là vô lý, bất thường, không giải thích được. Ông đưa ra bốn luận điểm để cãi lại. Luận điểm thứ ba nói rằng căn nào cho trước cũng là một số, còn luận điểm thứ tư nói rằng không có số nào vô lý hay bất thường cả. Thời ấy người ta xem các loại số khác nhau là những thứ tách biệt, còn ông muốn tất cả chung một loại: số. Ông không chứng minh rằng căn có thật. Muốn thế phải có một quy tắc về điểm cuối của một tập hợp, mà phải hơn hai trăm năm nữa mới có người viết ra. Nhưng ông tin chắc rằng hàng rào ấy cắt được.

*Nguồn: J. J. O'Connor và E. F. Robertson, "The real numbers: Pythagoras to Stevin", MacTutor History of Mathematics Archive.*

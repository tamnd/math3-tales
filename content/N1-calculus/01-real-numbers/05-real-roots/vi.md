---
title: Cạnh của khu vườn vuông
form: 2
quote: "Tôi chẳng có ác cảm gì với toán học. Tôi chỉ xin là phải còn thừa một ít."
by: "Con dê sau nhà đò"
---

Sau nhà đò có một con dê được ký hợp đồng hẳn hoi. Bà Fenoth, người lái đò, viết tờ hợp đồng ấy vào một lúc mềm lòng, và nó chỉ có một dòng: cỏ thừa bao nhiêu thì về phần dê.

Nay bà có hai luống cỏ hình vuông, mỗi luống cạnh $10$ mét, và bà muốn gộp thành một khu vườn vuông duy nhất. Cỏ phải dùng cho hết. Bà sẽ xắn cỏ thành từng dải, từng mảnh, cần vụn đến đâu cũng được, rồi lát lại bên trong một hàng rào vuông. Hàng rào cắt từ khúc đuôi của sợi dây đò mới, sợi dây có nhiều vạch hơn cả các phân số. Bà chỉ cần biết phải cắt ở vạch nào.

Oliver bảo chuyện này dễ. Con dê nghe câu ấy nhiều lần rồi, nên tìm chỗ râm nằm xuống chờ.

## Phần của con dê

Ta lấy $10$ mét làm đơn vị độ dài. Khi đó mỗi luống có diện tích $1$, và khu vườn phải có diện tích $2$. Nếu cạnh vườn là $s$ thì diện tích là $s\cdot s=s^2$. Vậy cần một cạnh có $s^2=2$.

Oliver bắt đầu với $1{,}4$, vì bình phương của nó là $1{,}96$, gần đúng rồi còn gì. Hai bạn lát xong khu vườn thì thừa bốn mét vuông cỏ. Con dê ăn hết. Oliver bèn sửa số của mình cho tốt hơn.

| Cạnh hàng rào | Diện tích vườn | Phần thừa cho dê |
|---:|---:|---|
| 1,4 | 1,96 | 4 mét vuông |
| 1,41 | 1,9881 | 1,19 mét vuông |
| 1,414 | 1,999396 | khoảng 6 đềximét vuông, bằng tấm thảm chùi chân |
| 1,4142 | 1,99996164 | khoảng 38 xentimét vuông, bằng một lát bánh mì |

![Hình 1. Hai luống cỏ và một khu vườn. Hàng rào càng chuẩn thì dê càng được ít, và với hàng rào nào trong số này dê cũng còn có phần.](figs/01-vi.svg)

"Thêm một chữ số nữa," Oliver nói, "là nó nhịn đói." Nhưng cậu có viết thêm chữ số đến mùa đông cũng không xong. Một số như $1{,}4142$ là phân số, mà không phân số nào có bình phương bằng $2$. Dùng những số ấy thì lúc nào cũng còn phần cho dê, dù chỉ một nhúm.

Cũng có thể khôn khéo hơn: cắt mỗi luống theo đường chéo, bốn hình tam giác ghép lại thành một hình vuông, không thừa cọng nào. Vườn thì có đấy, nhưng bà Fenoth hỏi một cái vạch. Vả lại với ba luống thì mẹo này không dùng được.

Trên sợi dây mới có một vạch chưa ai thử. Xưởng bện dây đặt vạch ấy theo quy tắc thứ mười hai của nhà đò, tức là tiên đề về tính đầy đủ. Hãy lấy mọi số lớn hơn $0$ có bình phương bé hơn $2$. Chỗ $s$ là chỗ đầu tiên mà không số nào trong đám ấy vượt qua, nói cách khác là cận trên đúng của chúng. Đó có phải cạnh khu vườn không? Nghe thì có lý. Nhưng quy tắc chỉ nói rằng có một chỗ như vậy. Còn $s^2$ bằng bao nhiêu thì quy tắc không nói một lời.

Nếu $s$ lớn hơn $0$ và $s^2=2$ thì $s$ được gọi là **căn bậc hai** của $2$, viết là $\sqrt2$. Lúc này đó mới là một cái tên chưa có chủ.

Với $s^2$ có ba khả năng: bé hơn $2$, lớn hơn $2$, hoặc bằng $2$. Con dê mong khả năng thứ nhất.

## Nếu hàng rào ngắn quá

Giả sử $s^2$ bé hơn $2$. Khi đó còn thừa cỏ. Alice bảo rằng đã thừa thì có thể nới hàng rào ra một chút mà vẫn thừa. Ta xem thử với $s=1{,}4$, khi còn thừa $0{,}04$.

Nới hàng rào thêm một đoạn ngắn $h$ thì khu vườn rộng thêm hai dải và một góc nhỏ. Mỗi dải có diện tích $s\cdot h$, còn góc có diện tích $h\cdot h$.

![Hình 2. Khu vườn nới thêm h ở hai phía. Nó được thêm hai dải và một góc nhỏ.](figs/02-vi.svg)

$$(s+h)^2-s^2=2sh+h^2=(2s+h)\,h$$

$h$ được phép lớn đến đâu để vẫn đủ cỏ? Cạnh $s$ không quá $2$, vì không số nào có bình phương bé hơn $2$ mà vượt qua $2$. Còn $h$ thì sẽ bé hơn $1$. Vậy $2s+h$ bé hơn $5$, và khu vườn rộng thêm chưa tới $5h$. Ta lấy $h$ bằng một phần năm chỗ cỏ thừa. Ở đây là $0{,}04:5=0{,}008$. Hàng rào mới có cạnh $1{,}408$, và

$$1{,}408^2=1{,}982464<2.$$

Được rồi, mà lần nào cũng được theo đúng cách ấy: năm lần một phần năm chỗ thừa thì bằng chỗ thừa, còn khu vườn rộng thêm ít hơn thế.

Nhưng hãy nhìn lại việc ta vừa làm. Số $1{,}408$ có bình phương bé hơn $2$, và nó nằm xa hơn $1{,}4$. Vậy $1{,}4$ không phải là chỗ mà không số nào trong đám ấy vượt qua. Với mọi $s$ có $s^2<2$, chuyện cũng y như vậy. Trong khi $s$ của ta lại là chỗ không số nào vượt qua. Vậy $s^2$ không bé hơn $2$.

Con dê ngẩng đầu lên.

## Nếu hàng rào dài quá

Bây giờ giả sử $s^2$ lớn hơn $2$. Khi đó thiếu cỏ, và có chỗ còn trơ đất. Lấy $s=1{,}5$. Diện tích là $2{,}25$, thiếu $0{,}25$. Lần này ta rút hàng rào ngắn đi một đoạn $h$. Khu vườn mất hai dải diện tích $s\cdot h$, hai dải ấy chồng lên nhau ở góc, nên phần mất đi ít hơn $2sh$. Vì $s$ không quá $2$, phần ấy không quá $4h$.

![Hình 3. Khu vườn thu lại h ở hai phía. Hai dải chồng lên nhau ở góc, nên phần mất đi ít hơn 2sh.](figs/03-vi.svg)

Ta lấy $h$ bằng một phần tư chỗ thiếu. Ở đây là $0{,}25:4=0{,}0625$. Hàng rào mới có cạnh $1{,}4375$, và bình phương của nó khoảng $2{,}066$, vẫn lớn hơn $2$. Vậy một số có bình phương bé hơn $2$ cũng không thể vượt qua $1{,}4375$. Thế thì $1{,}5$ đâu phải chỗ *đầu tiên* mà chúng không vượt qua. Còn một chỗ sớm hơn.

Với mọi $s$ có $s^2>2$, chuyện cũng như vậy, mà $s$ của ta lại là chỗ đầu tiên. Vậy $s^2$ không lớn hơn $2$.

Không bé hơn, cũng không lớn hơn, thì chỉ còn một khả năng.

$$s^2=2$$

Cận trên đúng có hai nửa, và nửa nào cũng đã làm xong phần việc của mình. "Không ai vượt qua" loại đi những hàng rào quá ngắn. "Chỗ đầu tiên" loại đi những hàng rào quá dài.

Bà Fenoth cắt dây ở vạch ấy, hai bạn lát cỏ, và không thừa một cọng, cũng không hở một khe. Chuyện sau đó xin để người chứng kiến kể lại.

::: {.verse}
**Phần cỏ của dê**

| Thứ Hai cỏ hãy còn thừa,
| Dê nhai từ sáng đến trưa chưa rồi.
| Thứ Ba hàng cọc nhích thôi,
| Còn như lát bánh, nhón đôi ba lần.
| Thứ Tư đo lại từng phân,
| Dê tìm một ngọn, tần ngần hồi lâu.
| Thứ Năm, Alice gật đầu:
| Khít rồi, chẳng sót nơi đâu cọng nào.
| Dê nhìn, dê chẳng kêu gào,
| Chứng minh viết, để hồi nào trên bàn.
| Dê ăn sạch, chẳng phàn nàn,
| Sáng hôm sau chỉ còn bàn trống trơn.
:::

![Hình 4. Đường cong của các bình phương. Những số có bình phương bé hơn 2 dừng lại ở một chỗ, và ở đó đường cong cao đúng 2.](figs/04-vi.svg)

## Ba luống cỏ và một hộp trà

May thay, chứng minh thì viết lại được, và lúc viết lại mới thấy rằng số $2$ chẳng đóng vai gì đặc biệt. Ba luống cỏ cần một cạnh có bình phương bằng $3$. Hãy lấy các số có bình phương bé hơn $3$, đến chỗ đầu tiên mà không số nào vượt qua, rồi dùng các dải cỏ mà chỉ ra rằng bình phương ở đó không thể bé quá, cũng không thể lớn quá. Với số $x$ lớn hơn $0$ bất kỳ cũng làm được như thế.

Với cái hộp cũng vậy. Bà Fenoth có một hộp trà hình lập phương, và bà muốn một hộp lập phương đựng được gấp đôi. Cạnh dài gấp đôi thì đựng gấp tám, quá nhiều. Bà cần một cạnh có $s\cdot s\cdot s=s^3=2$. Hình lập phương nới thêm $h$ thì được thêm ba tấm, ba thanh và một viên nhỏ, và khi $h$ nhỏ thì tất cả những thứ ấy cộng lại cũng nhỏ.

![Hình 5. Hình lập phương nới thêm h thì được thêm ba tấm, ba thanh và một viên nhỏ.](figs/05-vi.svg)

Vậy có **căn bậc ba** của $2$, khoảng $1{,}26$, và với mỗi số nguyên $n$ có **căn bậc $n$**. Cây đàn piano cần căn bậc mười hai. Từ phím này sang phím kế bên, người lên dây đàn cho tần số tăng theo cùng một hệ số, và sau mười hai phím thì tần số phải gấp đôi. Hệ số ấy là số có lũy thừa bậc mười hai bằng $2$, khoảng $1{,}0595$. Không có số ấy thì cây đàn cũng như con đò không có bến.

Một số có thể có hai căn khác nhau không? Hai khu vườn có cạnh khác nhau thì diện tích khác nhau, vì hàng rào dài hơn thì vườn rộng hơn. Vậy phía trên số $0$ chỉ có đúng một căn. Phía dưới số $0$ còn có $-\sqrt2$, nhưng hàng rào dài chừng ấy thì chẳng ai bán.

Thế có phải căn bao giờ cũng bé hơn số ban đầu không? Oliver nghĩ là phải, vì $\sqrt9=3$ và $\sqrt4=2$. Bạn thử với một phần tư luống cỏ xem.

| Số | 4 | 2 | 1 | 1/4 | 0,01 |
|---|---:|---:|---:|---:|---:|
| Căn bậc hai | 2 | khoảng 1,414 | 1 | 1/2 | 0,1 |

Hình vuông diện tích $\frac14$ có cạnh $\frac12$, mà $\frac12$ thì lớn hơn. Dưới $1$, căn lớn hơn số ban đầu.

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

![Hình 8. Từ chỗ cỏ thừa đến căn của mọi số dương.](figs/08-vi.svg)

Lá thư gửi bến thứ ba viết: "14,142 mét, và một con dê, nếu bên ấy có." Trước khi dán thư, Alice viết thêm mấy dòng cho người bạn ấy, nghe đâu là người thích việc gì cũng phải ngã ngũ:

::: {.verse}
**Không hơn, không kém**

| Bé quá thì còn chỗ
| Cho người bước vượt qua.
| Lớn quá thì lùi được,
| Vẫn đủ mặt cả nhà.
|
| Không bé, cũng không lớn,
| Thì bằng, chứ còn sao?
| Căn hai đứng ở đó,
| Chẳng thừa ngọn cỏ nào.
:::

Alice cứ nhìn mãi hình vẽ cách chia đôi. Khúc sau nằm trong khúc trước, và ngắn đi một nửa. Ta đã biết trước rằng $\sqrt2$ nằm trong tất cả các khúc ấy. Nhưng giả sử có người đưa cho bạn những khúc như thế, khúc nọ lồng trong khúc kia, không có khúc cuối, mà không cho biết chúng đang khép lại quanh cái gì. Liệu có phải lúc nào cũng có một thứ nằm trong tất cả các khúc ấy không?

## Bí mật toán học

> **Định lý.** Cho số thực $x>0$ và số nguyên $n\ge1$. Khi đó có đúng một số thực $y>0$ sao cho $y^n=x$. Số ấy gọi là **căn bậc $n$** của $x$, viết là $\sqrt[n]{x}$, với $n=2$ thì viết gọn là $\sqrt x$.
>
> **Nó ở đâu.** $y=\sup A$, trong đó $A$ là tập các số $t>0$ có $t^n<x$.
>
> **Vì sao.** Nếu $y^n<x$ thì $(y+h)^n<x$ với một $h>0$ đủ nhỏ, nên $y$ không phải là cận trên của $A$. Nếu $y^n>x$ thì với một $h>0$ đủ nhỏ, số $y-h$ cũng là cận trên của $A$, nên $y$ không phải là cận trên bé nhất. Vậy $y^n=x$.
>
> **Chia đôi.** Nếu $a^n<x\le b^n$ với $0\le a<b$, đặt $m=\frac{a+b}2$. Giữ $[m;b]$ nếu $m^n<x$, còn không thì giữ $[a;m]$. Sau $k$ bước, ta biết căn với sai số không quá $\frac{b-a}{2^k}$.

Cách đọc các ký hiệu: $y^n$ là $y\cdot y\cdots y$ với $n$ thừa số. $[a;b]$ là đoạn trên trục số từ $a$ đến $b$, kể cả hai đầu. Ký hiệu $\sup$ là cận trên đúng.

Các dải cỏ, các tấm và các thanh đều nằm trong một bất đẳng thức. Với $0\le a<b$ ta có

$$b^n-a^n\le n\,b^{n-1}(b-a).$$

Bất đẳng thức này nói rằng lũy thừa tăng nhiều nhất gấp $n\,b^{n-1}$ lần phần tăng của cạnh. Với $n=2$ thì đó là $b^2-a^2=(b+a)(b-a)\le2b(b-a)$, tức là hai dải cỏ. Để dùng được tiên đề, ta còn phải biết $A$ không rỗng và có cận trên. Tập $A$ chứa số $\frac{x}{1+x}$ và không vượt qua $1+x$.

Vậy $\sqrt2$ là một số thực, và không phải là phân số. Tập các số thực chứa nhiều hơn các phân số.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| $\sqrt2=\sup A$ | Hàng rào đầu tiên không quá ngắn | Chứng minh rằng căn có thật |
| Không thể bé quá | Lấy một phần năm chỗ thừa mà cỏ vẫn còn | Dùng tính chất "không ai vượt qua" |
| Không thể lớn quá | Bớt một phần tư chỗ thiếu | Dùng tính chất "chỗ đầu tiên" |
| Căn của số bé hơn $1$ | Một phần tư luống có cạnh bằng nửa cạnh luống | Đừng vội tin chữ "bé hơn" |
| Chia đôi | Khúc nọ lồng trong khúc kia | Tìm chữ số |

## Thử nghĩ xem

1. Một khu vườn có cạnh $1{,}2$, còn diện tích cần có là $1{,}5$. Thừa bao nhiêu cỏ? Hãy nới hàng rào thêm một phần năm chỗ thừa rồi kiểm tra rằng vẫn còn ngắn.
2. Làm hai bước chia đôi cho $\sqrt3$, bắt đầu từ $1$ và $2$.
3. Với những số $x\ge0$ nào thì $\sqrt x$ bằng $x$?

::: {.answers}
**Lời giải.** 1. $1{,}2^2=1{,}44$, nên thừa $0{,}06$. Một phần năm của $0{,}06$ là $0{,}012$, và $1{,}212^2=1{,}468944$, bé hơn $1{,}5$. 2. $1{,}5^2=2{,}25<3$, nên giữ $1{,}5$ và $2$. Rồi $1{,}75^2=3{,}0625>3$, nên giữ $1{,}5$ và $1{,}75$. 3. Chỉ có $0$ và $1$. Nếu $x>0$ và $\sqrt x=x$ thì $x=x^2$, chia hai vế cho $x$ được $x=1$.
:::

## Ghi chú lịch sử

**Không số nào là vô lý.** Căn bậc hai của tám từng mang tiếng xấu. Năm 1585, trong cuốn L'Arithmétique, Simon Stevin phàn nàn rằng các tác giả gọi những số như thế là vô lý, bất thường, không giải thích được. Ông đưa ra bốn luận điểm để cãi lại. Luận điểm thứ ba nói rằng căn nào cho trước cũng là một số, còn luận điểm thứ tư nói rằng không có số nào vô lý hay bất thường cả. Thời ấy người ta xem các loại số khác nhau là những thứ tách biệt, còn ông muốn tất cả chung một loại: số. Ông không chứng minh rằng căn có thật. Muốn thế phải có một quy tắc về chỗ kết thúc của một tập hợp, mà phải hơn hai trăm năm nữa mới có người viết ra. Nhưng ông tin chắc rằng hàng rào ấy cắt được.

*Nguồn: J. J. O'Connor và E. F. Robertson, "The real numbers: Pythagoras to Stevin", MacTutor History of Mathematics Archive.*

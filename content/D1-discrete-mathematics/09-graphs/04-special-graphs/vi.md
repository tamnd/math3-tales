---
title: Một kệ toàn bạn cũ
form: 2
quote: "Xin chào các bản đồ bằng tên. Phần lớn đã ở đây lâu hơn quý khách."
by: "Tấm thiếp trên kệ trong phòng bản đồ"
---

Cái hộp thứ bảy trên kệ tên là Petersen, và Oliver gõ gõ vào nắp xem ông ấy có nhà không.

Hai bạn được nhờ phủi bụi. Cái kệ chạy dọc tường phòng bản đồ, phía trên dãy ngăn kéo, trên kệ có bảy cái hộp, mặt trước hộp nào cũng gắn một tấm biển như biển tên trước cửa nhà. "Đó là những người cứ quay lại hoài," bà giữ bản đồ bảo. "Có bản đồ mới gửi đến, bà xem trước tiên có phải một trong số họ không. Phải thì bà biết gần hết về nó rồi, và được về nhà sớm." Trong mỗi hộp có một tấm gỗ cắm đinh ghim, giữa các ghim có căng sợi chỉ. Ghim là chấm, chỉ là đường nối, vậy mỗi tấm gỗ là một đồ thị. Ghim cắm đâu cũng được, quan trọng là sợi chỉ căng từ ghim nào sang ghim nào.

Cuối kệ còn cái hộp thứ tám đựng đồ cho hội hè mùa hạ. Oliver tìm thấy trong đó một túi đầy mũ giấy, nửa đỏ nửa trắng. Cậu đội cho mỗi cái ghim một chiếc mũ và đặt ra một luật: ở hai đầu mỗi sợi chỉ phải có một mũ đỏ và một mũ trắng. Tấm đầu tiên thì dễ. Nhưng có làm được với tất cả các bạn cũ không?

![Hình 1. Cái kệ với bảy chiếc hộp. Alice đọc tên, còn Oliver giữ mũ.](figs/01-vi.svg)

## Bốn người dễ quen

Alice lấy bốn hộp đầu xuống và chép tên của họ ra giấy. Con số nhỏ dưới chân chữ cái cho biết số chấm.

| Tên | Ký hiệu | Số chấm | Số đường |
|---|---|---:|---:|
| Đường Đi | $P_n$ | $n$ | $n-1$ |
| Vòng | $C_n$, với $n\ge3$ | $n$ | $n$ |
| Ngôi Sao, có $q$ chấm quanh chấm giữa | $K_{1,q}$ | $q+1$ | $q$ |
| Đầy Đủ | $K_n$ | $n$ | $n(n-1)/2$ |

**Đường đi** là một dãy chấm, chấm nào cũng nối với chấm kế tiếp. Oliver ghi rằng $P_5$ có năm đường nối. Nó có bốn, như bốn kẽ hở giữa năm ngón tay. Nối thêm chấm cuối với chấm đầu thì có thêm một đường, và ta được một chiếc **vòng**, tên gọi chính thức là **chu trình**. Trong **đồ thị hình sao**, một chấm nối với mọi chấm khác, còn các chấm kia không nối với ai nữa. Trong **đồ thị đầy đủ**, hai chấm bất kỳ đều được nối, như ta đã thấy ở truyện 9.2. Tấm gỗ có ghim mà không có sợi chỉ nào gọi là **đồ thị rỗng**. Nó không có hộp riêng.

![Hình 2. Đường đi, vòng, ngôi sao và đồ thị đầy đủ, mỗi đồ thị có năm chấm.](figs/02-vi.svg)

## Chiếc mũ cuối cùng

Đường đi không có gì khó: đỏ, trắng, đỏ, trắng, đỏ. Ngôi sao còn dễ hơn, mũ đỏ ở giữa, mũ trắng xung quanh. Vòng bốn chấm cũng xong. Nhưng tấm gỗ trong hộp lại có năm cái ghim xếp thành vòng. Đỏ, trắng, đỏ, trắng, đến cái ghim thứ năm thì Oliver mỗi tay cầm một chiếc mũ mà không chiếc nào dùng được. Cậu làm lại từ một ghim khác, rồi thử bắt đầu bằng mũ trắng. Bạn thử cùng cậu trên giấy đi, rồi hãy đọc tiếp.

![Hình 3. Vòng bốn chấm và vòng năm chấm. Cái ghim thứ năm đứng giữa một mũ đỏ và một mũ trắng. Chữ đ là đỏ, chữ t là trắng.](figs/03-vi.svg)

Khi ta đi dọc chiếc vòng, mỗi sợi chỉ làm màu mũ đổi một lần. Đổi hai, bốn, sáu lần thì gặp lại màu ban đầu, đổi một, ba, năm lần thì gặp màu kia. Về tới cái ghim xuất phát thì mũ của nó phải mang đúng màu của chính nó. Vậy một chiếc vòng đội được mũ khi và chỉ khi số chấm của nó là chẵn. Đồ thị nào có ở đâu đó một chiếc vòng với số chấm lẻ thì cũng không đội được, vì riêng chiếc vòng ấy đã hỏng rồi.

::: {.verse}
**Chiếc mũ cuối cùng**

| Chấm một đội mũ đỏ,
| Chấm hai trắng kề bên,
| Chấm ba lại mũ đỏ,
| Chấm bốn trắng, ngồi yên.
|
| Chấm năm nhìn trái, phải:
| "Đỏ đây, trắng cũng đây!
| Biết đội màu nào được?"
| Mèo nằm lên mũ ngay.
:::

Còn đồ thị đầy đủ? Hễ có ba chấm thì ba chấm ấy là một chiếc vòng ba chấm. Vậy chỉ $K_1$ và $K_2$ đội được mũ.

## Hai phía

Đồ thị đội được mũ gọi là **đồ thị hai phía**. Ta dồn hết mũ đỏ sang trái, hết mũ trắng sang phải. Khi ấy đường nào cũng đi từ phía trái sang phía phải, không đường nào nằm gọn trong một phía. Trong hộp thứ năm có ba ghim bên trái, bốn ghim bên phải, và số sợi chỉ nhiều hết mức một tấm như thế chứa được: ghim trái nào cũng nối với mọi ghim phải. Đồ thị này viết là $K_{3,4}$ và có $3\cdot4=12$ đường. Ngôi sao cũng thế, chỉ khác là bên trái có một ghim. Vì vậy ký hiệu của nó là $K_{1,q}$.

![Hình 4. Mọi đường đều đi từ phía này sang phía kia. Các bậc ở mỗi phía cộng lại bằng số đường.](figs/04-vi.svg)

Ta gặp những đồ thị như thế ở mọi nơi có hai loại đồ vật nối với nhau: người và việc, thuyền và bến, từ và chữ cái trong từ. Chúng có một quy tắc riêng. Mỗi đường có đúng một đầu ở phía trái, nên các bậc phía trái cộng lại bằng số đường $m$. Phía phải cũng vậy. Trong hình, đó là $4+4+4=12$ và $3+3+3+3=12$.

Quy tắc này rất hợp với khiêu vũ. Trong hội mùa hạ, có người đeo nơ đỏ, có người đeo nơ trắng, và điệu nào cũng là một người nơ đỏ nhảy với một người nơ trắng. Tan hội, ai cũng nói: "Tôi đã nhảy với đúng ba người." Thế thì số người nơ đỏ bằng số người nơ trắng. Thật vậy, nếu có $p$ người nơ đỏ và $q$ người nơ trắng thì $3p$ và $3q$ đều là số cặp đã nhảy, nên $p=q$. Còn nếu ai cũng nói "không nhảy với ai" thì ta chẳng biết thêm gì, vì $0\cdot p=0\cdot q$ lúc nào cũng đúng.

## Ba ngọn đèn bên cửa sổ

Trên tấm gỗ của hộp thứ sáu, mỗi cái ghim đeo một mẩu giấy: $000$, $001$, $010$ và cứ thế. Ông của bà giữ bản đồ ngày trước làm nghề báo tín hiệu. Ông có ba ngọn đèn bên cửa sổ, mỗi ngọn sáng hoặc tắt, $1$ hoặc $0$. Vậy có $2\cdot2\cdot2=8$ tín hiệu. Tay ông chậm, nên mỗi lần ông chỉ đổi được một ngọn. Hai tín hiệu được nối nếu chúng khác nhau ở đúng một ngọn đèn.

Oliver nhìn các sợi chỉ và thấy một con xúc xắc. Đúng là nó: tám đỉnh và mười hai cạnh. Với một ngọn đèn, ta có hai chấm và một đường. Với hai ngọn, ta có hình vuông, tức là hai bản sao của đường ấy, có nối các chấm sinh đôi. Hai chấm sinh đôi là hai chấm ở cùng một chỗ trong hai bản sao, như $01$ và $11$. Với ba ngọn, ta có hai hình vuông, các chấm sinh đôi cũng được nối.

![Hình 5. Một, hai, ba ngọn đèn. Mỗi lần ta lấy hai bản sao rồi nối các chấm sinh đôi. Đường mới tô màu cam.](figs/05-vi.svg)

Bốn ngọn đèn cho hai khối lập phương với các chấm sinh đôi được nối, và chẳng ai phải tưởng tượng ra một căn phòng để chứa nó. Nó là một danh sách chấm và một danh sách đường nối. Đồ thị này gọi là **siêu lập phương** $Q_d$, với $d$ là số ngọn đèn. Nó có $2^d$ chấm. Ở mỗi chấm có $d$ đường, mỗi ngọn đèn đổi được cho một đường. Theo bổ đề bắt tay ở truyện 9.3, các bậc cộng lại là $d\cdot2^d$, bằng hai lần số đường. Vậy siêu lập phương có

$$\frac{d\cdot2^d}2=d\cdot2^{d-1}$$

đường, và $Q_4$ có $16$ chấm với $32$ đường.

Thế còn mũ? Tín hiệu nào có số đèn sáng là số chẵn thì đội mũ đỏ, các tín hiệu khác đội mũ trắng. Khi đổi một ngọn đèn, số đèn sáng tăng hoặc giảm một, nên đường nào cũng có đủ hai màu. Ông của bà giữ bản đồ đã dùng đúng mẹo ấy. Ông chỉ gửi tín hiệu đỏ. Nếu bờ bên kia đọc nhầm một ngọn đèn, tín hiệu bỗng thành màu trắng, và người bên ấy biết ngay có chuyện trục trặc.

## Cái hộp cuối dãy

Vậy là còn Petersen. Trong hộp có một tấm gỗ mười cái ghim, kèm một mẩu giấy nói về năm người gác đêm mang số từ $1$ đến $5$. Mỗi phiên gác có hai người. Vậy có $5\cdot4/2=10$ phiên, và đó là các chấm. Hai phiên được nối nếu không ai có mặt trong cả hai.

![Hình 6. Mười phiên gác. Hai phiên được nối nếu không có người gác chung. Các đường màu cam làm thành một vòng năm chấm.](figs/06-vi.svg)

Lấy phiên $12$. Phiên kia phải chọn người trong $3,4,5$, và có ba cách: $34$, $35$, $45$. Vậy chấm nào cũng có bậc $3$, và có $10\cdot3/2=15$ đường. Có ba phiên nào đôi một nối với nhau không? Muốn thế phải có sáu người gác, mà chỉ có năm. Vậy đồ thị này không có vòng ba chấm. Vòng bốn chấm cũng không có. Giả sử có một vòng như thế, và hãy nhìn hai chấm đối diện trong đó. Chúng không nối với nhau, vì nếu nối thì cùng với một chấm thứ ba chúng thành vòng ba chấm. Vậy hai phiên ấy chung một người, chẳng hạn $12$ và $13$. Hai chấm còn lại của vòng nối với cả hai, nên không được có mặt $1$, $2$ và $3$. Chỉ còn $4$ và $5$, mà hai người này chỉ làm thành một phiên. Chiếc vòng thì cần hai.

![Hình 7. Phiên 12 và phiên 13 có một láng giềng chung. Muốn thành vòng bốn chấm thì phải có thêm một láng giềng chung nữa.](figs/07-vi.svg)

Oliver đã bày sẵn mũ ra. "Cháu có một quy tắc," cậu nói. "Nếu ở ghim nào cũng có ba sợi chỉ, mà không có vòng ba chấm lẫn vòng bốn chấm, thì đội được mũ." Nghe rất xuôi. Rồi Alice lần từ $12$ sang $34$, sang $15$, sang $23$, sang $45$ và về lại $12$. Một vòng năm chấm! Oliver đòi gì tấm gỗ này có đủ cả, vậy mà mũ vẫn không đội được.

Đó là **đồ thị Petersen**. Khi có ai chạy đến khoe một quy tắc mới đúng cho mọi đồ thị, bà giữ bản đồ lấy cái hộp này xuống trước tiên, xem ở đây quy tắc có còn đúng không. Lạ thay, rất nhiều lần nó hỏng ngay ở đây.

| Bạn cũ | Đội mũ hai màu được không? | Vì sao |
|---|---|---|
| Đường đi $P_n$ | Được | Cứ đi dọc theo mà đổi màu |
| Ngôi sao $K_{1,q}$ | Được | Một màu ở giữa, màu kia xung quanh |
| Vòng $C_n$ | Khi $n$ chẵn | Mỗi sợi chỉ làm màu đổi một lần |
| Đầy đủ $K_n$ | Khi $n\le2$ | Ba chấm là một vòng ba chấm |
| Hai phía $K_{p,q}$ | Được | Sinh ra đã như thế |
| Siêu lập phương $Q_d$ | Được | Số đèn sáng chẵn hoặc lẻ |
| Petersen | Không | Có một vòng năm chấm |

## Con đường đã đi

![Hình 8. Vì sao đội được mũ, và vì sao không.](figs/08-vi.svg)

Phủi bụi xong các tấm gỗ, Alice ghim lên kệ một tờ giấy.

::: {.verse}
**Biển tên trước cửa**

| Đường đi có trước có sau,
|     Vòng thì chấm cuối nối đầu, khép ngay.
| Ngôi sao một chấm cầm dây,
|     Nhà Đầy Đủ nối cả bày với nhau.
|
| Petersen lắc cái đầu:
|     "Luật hay đến mấy, để lâu hẵng mừng."
| Xưa nay bao luật lẫy lừng
|     Vào tay ông ấy nửa chừng gãy đôi.
:::

Mèo Euclid ngủ trên chiếc mũ thừa. Oliver vẫn giơ tấm gỗ của hộp cuối cùng lên trước ngọn đèn. Mười chấm có $10\cdot9/2=45$ cặp, mà chỉ có mười lăm sợi chỉ. Vậy ba mươi cặp không được nối. Giữa các sợi chỉ cậu thấy rất nhiều khoảng trống, và càng nhìn lâu, chúng càng giống một cái gì đó. Nếu căng chỉ vào mọi khoảng trống rồi gỡ hết chỉ cũ đi, thì trên tấm gỗ sẽ là gì?

## Bí mật toán học

> **Đường đi, chu trình, ngôi sao, đồ thị đầy đủ:** $P_n$ có $n$ đỉnh xếp thành dãy, mỗi đỉnh nối với đỉnh kế tiếp, và có $n-1$ cạnh. **Chu trình** $C_n$ với $n\ge3$ có thêm một cạnh nối đỉnh cuối với đỉnh đầu. Trong ngôi sao $K_{1,q}$, một đỉnh nối với $q$ đỉnh khác, và không còn cạnh nào nữa. Trong $K_n$, hai đỉnh khác nhau bất kỳ đều được nối.
>
> **Đồ thị hai phía:** các đỉnh có thể chia thành hai phía sao cho mỗi cạnh có một đầu ở mỗi phía. Nếu hai phía có $p$ và $q$ đỉnh và có đủ $pq$ cạnh giữa chúng, đó là **đồ thị hai phía đầy đủ** $K_{p,q}$.
>
> **Vòng và hai phía:** $C_n$ là đồ thị hai phía khi và chỉ khi $n$ chẵn. Đồ thị chứa một chu trình có độ dài lẻ thì không phải là đồ thị hai phía.
>
> **Hai tổng:** trong một đồ thị hai phía có $m$ cạnh, các bậc ở mỗi phía cộng lại bằng $m$.
>
> **Siêu lập phương:** các đỉnh của $Q_d$ là những dãy gồm $d$ chữ số $0$ hoặc $1$. Hai đỉnh được nối nếu chúng khác nhau ở đúng một vị trí. $Q_d$ có $2^d$ đỉnh, $d\cdot2^{d-1}$ cạnh, và là đồ thị hai phía.
>
> **Đồ thị Petersen:** các đỉnh là mười cặp lấy từ năm vật. Hai đỉnh được nối nếu hai cặp không có gì chung. Nó có $15$ cạnh, mọi bậc đều là $3$, và không có chu trình nào dài $3$ hoặc $4$.

Độ dài của một chu trình là số cạnh của nó. Có phải chu trình lẻ là thứ duy nhất làm hỏng việc chia hai phía? Đúng vậy, và Chương 10 kể vì sao.

## Sổ tay của Alice

| Ý | Hình để nhớ | Dùng để làm gì |
|---|---|---|
| Đường đi và vòng | Năm ngón tay, bốn kẽ hở | Đếm đường nối mà không nhầm |
| Đồ thị hai phía | Mũ đỏ bên trái, mũ trắng bên phải | Nói về hai loại đồ vật |
| Vòng lẻ | Chiếc mũ cho cái ghim thứ năm | Chứng tỏ hai màu không đủ |
| Tổng ở hai phía | "Tôi đã nhảy với đúng ba người" | So hai nhóm mà không cần đếm |
| Siêu lập phương | Hai bản sao, nối các chấm sinh đôi | Tín hiệu và lỗi trong tín hiệu |
| Petersen | Mười phiên gác hai người | Thử một quy tắc trước khi tin |

## Thử nghĩ xem

1. $K_{3,5}$ có bao nhiêu chấm, bao nhiêu đường? Các bậc là bao nhiêu?
2. Con mã trên bàn cờ vua luôn nhảy từ ô trắng sang ô đen hoặc ngược lại. Nó có thể về đúng ô ban đầu sau đúng $7$ nước không?
3. Trong một đồ thị, chấm nào cũng có bậc $3$, và đồ thị đội được mũ hai màu. Nó có thể có chín chấm không?

::: {.answers}
**Lời giải.** 1. Có $8$ chấm và $15$ đường. Ba chấm ở một phía có bậc $5$, năm chấm ở phía kia có bậc $3$. 2. Không. Các ô và các nước nhảy làm thành một đồ thị hai phía, trắng và đen chính là hai màu mũ. Sau một số lẻ nước, con mã đứng ở ô khác màu. 3. Không. Nếu hai phía có $p$ và $q$ chấm thì $3p=3q$, nên $p=q$, và số chấm là chẵn. Bổ đề bắt tay cũng nói thế: $9\cdot3$ là số lẻ.
:::

## Ghi chú lịch sử

**Đồ thị làm hỏng một quy tắc.** Cái hộp mang tên nhà toán học Đan Mạch Julius Petersen. Năm 1891 ông công bố một bài dài về những đồ thị có mọi bậc bằng nhau. Đồ thị mười chấm không có trong bài ấy. Nó xuất hiện trong một bài sau, năm 1898, để chống lại một khẳng định nghe rất xuôi: nếu mọi bậc đều là $3$, và nếu cắt đường nào đi nữa thì đồ thị vẫn liền một mảnh, thì có thể tô các đường bằng ba màu sao cho không có hai đường cùng màu gặp nhau ở một chấm. Với mười phiên gác, điều đó không đúng. Trong loại này, không đồ thị nào nhỏ hơn bác được khẳng định ấy.

*Nguồn: Andries E. Brouwer, "The Petersen graph", win.tue.nl, và J. J. O'Connor và E. F. Robertson, "Julius Petersen", MacTutor, cùng đọc ngày 31 tháng 12 năm 2026.*

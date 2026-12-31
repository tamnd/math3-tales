---
title: Chỗ trũng và ngọn đồi
form: 2
quote: "Tôi có lạc đâu. Tôi chỉ xuống dốc trước mọi người thôi."
by: "Tảng pho mát tròn, nói với đoàn người đi tìm"
---

Trong sổ của Hội Đi Bộ, thành viên đầu tiên xuống tới thung lũng là một tảng pho mát. Tảng ấy tròn. Hôm đó cả hội dừng chân ăn trưa, đặt nó xuống một chỗ mà bản đồ ghi là bằng phẳng, và nó đi hết mười một phút. Nay hội viết thư cho cửa hiệu sau chợ. *Nhờ bà chép lại con đường cũ, những chỗ có thể ngồi ăn trưa. Chỉ bằng phẳng thôi thì không được. Bằng phẳng chúng tôi thử rồi.*

Lũ chuột đã ghé cả ngăn kéo đựng các con đường. Còn lại năm mẩu giấy, mỗi mẩu nằm dưới một cây đinh, mỗi mẩu thuộc một khúc đường khác nhau. Trên mẩu nào độ cao cũng tính từ cây đinh, nên bằng $0$, và độ dốc cũng bằng $0$. Người sao chép xếp chúng thành một hàng. Cả năm chỗ đều bằng phẳng, mà ở chỗ bằng phẳng thì đã từng mất một tảng pho mát.

Phải biết thêm điều gì về một chỗ bằng phẳng rồi mới dám đặt pho mát lên?

## Ba kiểu bằng phẳng

![Hình 1. Ba chỗ trên cùng một con đường. Ở chỗ nào độ dốc cũng bằng 0. Chỉ trong chỗ trũng, tảng pho mát mới quay về khi có ai lỡ chạm vào.](figs/01-vi.svg)

Đường có thể bằng ở đáy một chỗ trũng, trên đỉnh một ngọn đồi, hoặc ở một bậc thềm, nơi nó nghỉ một chút rồi lại đi tiếp theo hướng cũ. Vạch dốc trong truyện đầu, tức tiếp tuyến, ở cả ba chỗ đều là cùng một vạch nằm ngang. Vậy độ dốc không phân biệt được chúng. Alice tìm con số tiếp theo trên các mẩu giấy, là độ uốn. Ở hai mẩu đầu, số này khác $0$:

| Mẩu | Độ cao | Độ dốc | Độ uốn | Bản chép |
|---|---:|---:|---:|---|
| A | 0 | 0 | 2 | $x^2$ |
| B | 0 | 0 | −2 | $-x^2$ |

Trong các bản vẽ này, một đơn vị là mười mét, cả dọc đường lẫn chiều cao. Vậy cách cây đinh một mét là $x=0{,}1$, và ở đó bản chép của A cao $0{,}1^2=0{,}01$, tức là hơn cây đinh mười xentimét. Bản chép của B thì thấp hơn cây đinh mười xentimét.

## Độ uốn làm gì với độ dốc

Oliver bảo đấy mới là bản chép. Biết đâu con đường thật lại khác. Vậy phải hiểu vì sao độ uốn quyết định được cả con đường, chứ không riêng gì nét vẽ.

Độ uốn là độ dốc của độ dốc. Nó cho biết độ dốc thay đổi thế nào khi ta bước đi. Ở cây đinh A độ dốc bằng $0$, còn độ uốn $2$ nói rằng độ dốc đang tăng, cứ mỗi mét thêm khoảng $0{,}2$. Vậy sang phải một mét, độ dốc khoảng $0{,}2$, đường đi lên. Lùi sang trái một mét, độ dốc khoảng $-0{,}2$: ai đi từ bên trái tới thì vẫn đang xuống dốc. Xuống, rồi bằng, rồi lên. Đó là một chỗ trũng. Ở cây đinh B thì ngược lại hết: lên, rồi bằng, rồi xuống. Đó là một ngọn đồi.

| Cách cây đinh | −2 m | −1 m | 0 | 1 m | 2 m |
|---|---:|---:|---:|---:|---:|
| Độ dốc ở A | −0,4 | −0,2 | 0 | 0,2 | 0,4 |
| Độ dốc ở B | 0,4 | 0,2 | 0 | −0,2 | −0,4 |

![Hình 2. Hai chỗ A và B với những vạch dốc ngắn. Ở A, các vạch chuyển từ xuống sang lên. Ở B, từ lên sang xuống. Chiều cao được vẽ to gấp đôi chiều ngang.](figs/02-vi.svg)

Bảng này nói về hai bản chép. Nhưng lý lẽ thì chỉ cần độ uốn ở cây đinh. Ở cây đinh, độ dốc bắt đầu từ $0$. Vậy độ dốc tại $x$ chính là toàn bộ phần đã thêm được dọc đường, và đem chia cho quãng đường $x$ thì biết mỗi đơn vị thêm được bao nhiêu. Càng lại gần cây đinh, phân số ấy càng tiến dần tới độ uốn. Nếu độ uốn là $2$ thì đủ gần cây đinh, phân số lớn hơn $1$, vậy là dương. Phân số dương thì tử và mẫu cùng dấu. Vậy bên trái cây đinh độ dốc âm, bên phải độ dốc dương, mà Chương 8 đã chỉ ra rằng đường đi xuống ở nơi độ dốc âm và đi lên ở nơi độ dốc dương. Độ uốn dương nào cũng cho kết luận ấy, dù chỉ là $0{,}001$, và với độ uốn âm thì cũng lý lẽ ấy, đổi dấu.

Đây là **dấu hiệu đạo hàm cấp hai**. Chỗ bằng phẳng có độ uốn dương là chỗ trũng, có độ uốn âm là ngọn đồi. Trong toán học, hai chỗ ấy gọi là cực tiểu địa phương và cực đại địa phương.

Người ta dùng dấu hiệu này khi muốn một thứ lớn nhất hoặc nhỏ nhất. Lấy bốn mươi mét hàng rào quây một mảnh vườn chữ nhật. Nếu một cạnh dài $x$ mét thì cạnh kia dài $20-x$ mét, và diện tích là $x(20-x)$. Đường cong này có độ dốc $20-2x$, nên chỉ nằm ngang ở một chỗ, là $x=10$. Độ uốn là $-2$, vậy đó là ngọn đồi. Còn ở hai đầu, $x=0$ và $x=20$, thì chẳng còn chút diện tích nào. Vậy mảnh vườn vuông là mảnh rộng nhất.

::: {.verse}
**Pho mát tự chọn**

| Chỗ này phẳng lắm, đặt lên,
| Tưởng đâu pho mát nằm yên cả ngày.
| Hai bên đất dốc, ai hay,
| Buông tay một cái, lăn ngay xuống đồi.
| Phẳng thôi chưa giữ được tôi,
| Hai bên đất phải cao, rồi hãy buông.
:::

## Chỉ hơn hàng xóm

Chữ "gần" trong lý lẽ trên rất quan trọng. Hội Đi Bộ còn giữ được trọn vẹn một khúc đường, vẽ trên một tờ riêng: $x^3-3x$. Ở tờ này, $x$ tính bằng trăm mét dọc đường, còn độ cao tính bằng mét. Độ dốc của nó là $3x^2-3$, bằng $0$ tại $x=-1$ và $x=1$. Độ uốn là $6x$. Vậy tại $-1$ độ uốn là $-6$, ở đó có một ngọn đồi cao hai mét. Tại $1$ độ uốn là $6$, ở đó có một chỗ trũng sâu hai mét.

Oliver đặt ngón tay vào chỗ trũng và bảo đây là chỗ thấp nhất của con đường. Rồi cậu cho ngón tay đi sang trái, vượt đồi, xuống sườn bên kia. Tại $x=-2$ ngón tay lại ở độ sâu hai mét, và tại $x=-3$ thì đã xuống mười tám mét.

![Hình 3. Con đường có đồi tại âm 1 và chỗ trũng tại 1. Chỗ trũng thấp hơn quanh nó, nhưng đầu bên trái con đường còn thấp hơn nữa.](figs/03-vi.svg)

Chỗ trũng thấp hơn những chỗ quanh nó, và dấu hiệu kia chỉ dám hứa đến thế. Muốn tìm chỗ thấp nhất của cả một quãng, phải so mọi chỗ trũng trong quãng với nhau, và so với cả hai đầu quãng.

## Khi độ uốn không nói gì

Ba mẩu còn lại thì khó hơn. Độ dốc bằng $0$, mà độ uốn cũng bằng $0$.

| Mẩu | Độ dốc | Độ uốn | Số thứ ba | Số thứ tư | Sang trái một mét | Sang phải một mét |
|---|---:|---:|---:|---:|---:|---:|
| C | 0 | 0 | 6 | 0 | −1 cm | +1 cm |
| D | 0 | 0 | 0 | 24 | +1 mm | +1 mm |
| E | 0 | 0 | 0 | −24 | −1 mm | −1 mm |

Các bản chép là $x^3$, $x^4$ và $-x^4$. C là một bậc thềm. D là chỗ trũng, E là ngọn đồi, cả hai phẳng tới mức mắt thường không nhìn ra. Độ uốn ở cả ba chỗ đều bằng $0$, nên thấy độ uốn bằng $0$ thì ta chưa biết thêm được gì.

![Hình 4. Ba chỗ có độ uốn bằng 0, vẽ từ năm mét bên trái đến năm mét bên phải. C đi tiếp theo hướng cũ, D là chỗ trũng, E là ngọn đồi. Ở hai đầu hình, C cách vạch ngang 1,25 mét, D và E cách 62,5 xentimét.](figs/04-vi.svg)

Vậy cái gì quyết định? Alice đọc tiếp cho tới khi gặp một số khác $0$. Số đầu tiên như thế cho mảnh đầu tiên của bản chép, và gần cây đinh thì mảnh này mạnh nhất. Các mảnh sau có thêm thừa số $x$, mà ở đó $x$ thì nhỏ.

Gần là gần đến đâu? Lấy $x^2-10x^3$. Sang phải cây đinh một mét, mảnh đầu là mười xentimét, và mảnh thứ hai lấy đi mất cả mười. Cách cây đinh mười xentimét, mảnh đầu là một milimét, còn mảnh thứ hai chỉ bằng một phần mười của nó. Gần thêm mười lần nữa thì còn một phần trăm. Theo sau là những số khác thì cũng vậy, các số ấy chỉ quyết định mảnh đầu thắng sớm hay muộn. Vì sao điều này đúng cho cả con đường thật, chứ không riêng cho bản chép, thì phần bí mật toán học ở cuối truyện sẽ nói.

Giờ chỉ còn tính đến mảnh đầu, là một lũy thừa của $x$ nhân với một số. Lũy thừa chẵn không phân biệt bên nào: $(-0{,}1)^4$ bằng $0{,}1^4$. Vậy với lũy thừa chẵn, đường lên ở cả hai bên hoặc xuống ở cả hai bên, và dấu của con số cho biết là lên hay xuống. Lũy thừa lẻ thì cùng dấu với $x$. Đường lên ở một bên và xuống ở bên kia, đó là bậc thềm.

> **Quy tắc số đầu tiên.** Ở một chỗ nằm ngang, hãy tìm số đầu tiên khác $0$ đứng sau độ dốc. Nếu đó là số thứ hai, thứ tư, thứ sáu và cứ thế tiếp, thì dấu cộng cho chỗ trũng, dấu trừ cho ngọn đồi. Nếu đó là số thứ ba, thứ năm và cứ thế tiếp, thì chỗ ấy không trũng cũng không phải đồi.

Thế nếu đọc bao nhiêu số cũng chỉ thấy $0$ thì sao? Câu hỏi này sẽ trở lại ở truyện cuối của chương.

## Hai đường đi sát nhau tới đâu

C trông phẳng hơn A, và D phẳng hơn C. Điều này có tên gọi. Hai đường cong **tiếp xúc bậc $n$** tại một điểm nếu ở đó chúng bằng nhau về độ cao, về độ dốc, cứ thế cho tới đạo hàm cấp $n$, còn đạo hàm kế tiếp thì khác nhau. Một đường cong và tiếp tuyến của nó luôn bằng nhau về độ cao và độ dốc. Vậy $x^2$ tiếp xúc bậc $1$ với tiếp tuyến nằm ngang của nó, $x^3$ tiếp xúc bậc $2$, còn $x^4$ bậc $3$.

Tiếp tuyến có thể cắt ngang đường cong. Bậc thềm C ở bên trái thì nằm dưới tiếp tuyến, sang bên phải lại nằm trên. Ở đây mảnh kế tiếp quyết định. Nếu bậc tiếp xúc là số chẵn, như $x^3$, thì lũy thừa kế tiếp là lẻ, và đường cong đi xuyên qua. Nếu bậc tiếp xúc là số lẻ, đường cong nằm hẳn về một phía, ít ra là gần điểm ấy.

Đường ray cho thấy bậc tiếp xúc dùng để làm gì. Hãy nối một đoạn ray thẳng với một cung tròn bán kính $500$ mét, sao cho độ cao và độ dốc bằng nhau. Đó là tiếp xúc bậc $1$, và mắt nhìn thì mối nối không chê vào đâu được. Nhưng độ uốn ở đó nhảy từ $0$ lên $\frac1{500}$. Sức đẩy sang ngang bằng tốc độ nhân tốc độ nhân độ uốn. Tàu chạy $20$ mét một giây thì được $\frac{400}{500}=0{,}8$, còn trọng lượng, cũng đo theo cách ấy, là $9{,}8$. Vậy mọi người trên tàu đột nhiên bị xô một lực bằng khoảng một phần mười hai trọng lượng của mình. Vì thế giữa hai đoạn người ta đặt thêm một khúc ray có độ uốn tăng đều từ $0$ lên $\frac1{500}$. Khúc ấy dài $100$ mét thì không ai bị sánh canh ra bàn.

![Hình 5. Độ uốn dọc theo đường ray. Phía trên: ray thẳng nối liền với cung tròn. Phía dưới: có thêm một khúc ray với độ uốn tăng đều.](figs/05-vi.svg)

Người sao chép khuyên hội ăn trưa ở A. D cũng là chỗ trũng, nhưng một milimét thì khó gọi là bờ chắn. Hội gửi thư cảm ơn. Tảng pho mát nằm đúng chỗ đã đặt. Còn ổ bánh mì, thứ mà chẳng ai hỏi trước, hóa ra cũng tròn.

## Con đường đã đi

![Hình 6. Đường đi của truyện này. Khi độ dốc bằng 0, ta đọc tiếp cho tới khi một con số lên tiếng, và từ đó có ba ngả.](figs/06-vi.svg)

::: {.verse}
**Số đầu tiên lên tiếng**

| Toàn số 0? Đọc tiếp
|     Tới số khác mới thôi.
| Thứ tự chẵn: nhìn dấu,
|     Biết ngay trũng hay đồi.
|
| Thứ tự lẻ: cẩn thận,
|     Một bên dốc xuống rồi.
| Đặt pho mát ở đấy,
|     Nó xuống làng dạo chơi.
:::

Oliver vẫn nghĩ mãi về một milimét của D. Theo cậu, nhỏ thế thì cứ bỏ đi cho rồi. Người sao chép nhìn xuống sàn nhà, chỗ dưới gầm bàn có hai cái sọt giấy vụn. Một thứ phải nhỏ tới mức nào thì ta mới được vứt nó đi?

## Bí mật toán học

> **Dấu hiệu đạo hàm cấp hai.** Cho $f$ khả vi gần $c$, $f'(c)=0$, và $f''(c)$ tồn tại. Nếu $f''(c)>0$ thì $f$ có cực tiểu địa phương tại $c$. Nếu $f''(c)<0$ thì $f$ có cực đại địa phương tại $c$. Nếu $f''(c)=0$ thì dấu hiệu này không cho kết luận.
>
> **Số đầu tiên khác 0.** Cho $f'(c)=\dots=f^{(n-1)}(c)=0$, $f^{(n)}(c)\ne0$, và $f^{(n)}$ liên tục gần $c$. Nếu $n$ chẵn thì $c$ là cực tiểu địa phương khi $f^{(n)}(c)>0$, là cực đại địa phương khi $f^{(n)}(c)<0$. Nếu $n$ lẻ thì $c$ không phải cực trị.
>
> **Tiếp xúc.** $f$ và $g$ tiếp xúc bậc $n$ tại $a$ nếu $f^{(k)}(a)=g^{(k)}(a)$ với $k=0,\dots,n$ và $f^{(n+1)}(a)\ne g^{(n+1)}(a)$. Nếu $f^{(n+1)}$ liên tục gần $a$ và $n\ge1$ là bậc tiếp xúc với tiếp tuyến, thì gần $a$ đường cong đi xuyên qua tiếp tuyến khi $n$ chẵn, và nằm hẳn về một phía khi $n$ lẻ.

Điều thứ hai suy ra từ công thức Lagrange trong truyện thứ hai. Mọi mảnh ở giữa đều bằng $0$, nên

$$f(x)-f(c)=\frac{f^{(n)}(p)}{n!}(x-c)^n$$

với một $p$ nào đó giữa $c$ và $x$. Gần $c$, số $f^{(n)}(p)$ cùng dấu với $f^{(n)}(c)$, vì đạo hàm này liên tục. Phần còn lại là dấu của lũy thừa. Điểm mà ở đó đường cong chuyển từ uốn xuống sang uốn lên, hoặc ngược lại, gọi là điểm uốn. Sách giáo khoa cũng nói đường cong đổi giữa lồi và lõm. Nếu $f''(a)=0$ và $f'''(a)\ne0$ thì $a$ là một điểm uốn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Nằm ngang thì chưa đủ | Tảng pho mát xuống thung lũng trước nhất | Xem độ uốn ở mỗi chỗ nằm ngang |
| Dấu của độ uốn | Xuống, bằng, lên: chỗ trũng | Biết đó là chỗ lớn nhất hay nhỏ nhất |
| Địa phương | Chỗ trũng tại $1$ và đầu trái sâu thẳm | Không hứa đó là chỗ thấp nhất của cả đường |
| Số đầu tiên khác $0$ | Bậc thềm C, chỗ trũng D, ngọn đồi E | Đọc tiếp khi độ uốn không nói gì |
| Bậc tiếp xúc | Đường ray không xô người | Nói rõ hai đường đi sát nhau tới đâu |

## Thử nghĩ xem

1. Con đường $x^4-2x^2$ nằm ngang tại $-1$, $0$ và $1$. Bạn sẽ đặt pho mát ở chỗ nào trong ba chỗ ấy?
2. Hàm cosin có độ cao $1$ tại $0$, với tiếp tuyến nằm ngang $y=1$. Bậc tiếp xúc là bao nhiêu? Ở đó đường cong có đi xuyên qua tiếp tuyến không?
3. Có người nói: "Độ uốn bằng $0$, vậy ở đó đường cong thẳng." Mẩu giấy nào cho thấy câu này sai?

::: {.answers}
**Lời giải.** 1. Tại $-1$ hoặc $1$. Độ uốn là $12x^2-4$. Tại $\pm1$ nó bằng $8$, vậy đó là hai chỗ trũng. Tại $0$ nó bằng $-4$, vậy đó là ngọn đồi. 2. Độ dốc bằng nhau, nhưng độ uốn là $-1$ chứ không phải $0$. Vậy bậc tiếp xúc là $1$, số lẻ, và đường cong nằm dưới tiếp tuyến. 3. Cả C, D và E. Độ uốn chỉ bằng $0$ ngay tại cây đinh, còn hai bên thì con đường đều rời khỏi tiếp tuyến.
:::

## Ghi chú lịch sử

**Câu trả lời dài 763 trang.** Triết gia Berkeley từng viết rằng môn giải tích mới dựa trên những lập luận sai. Colin Maclaurin nghĩ có lẽ một người giỏi như thế chỉ vì đọc phải lời giải thích quá ngắn, nên ông viết một bản đầy đủ hơn. Bộ *Treatise of Fluxions* của ông ra năm 1742, gồm hai tập, $763$ trang. Trong đó có những kết quả quan trọng về cực đại và cực tiểu, và có cả trường hợp riêng của chuỗi Taylor với cây đinh ở $0$. Ngày nay trường hợp ấy mang tên ông, dù chính ông đã ghi công Taylor.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Colin Maclaurin", MacTutor.*

**Hai nghìn viên sỏi.** Có vật nào không lõm, làm bằng một chất đồng đều, mà chỉ có đúng một tư thế nằm vững, và đúng một tư thế đứng chông chênh như cây bút chì dựng trên đầu nhọn? Nhà toán học Vladimir Arnold cho là có thể có. Trong một kỳ nghỉ trên một hòn đảo Hy Lạp, Gábor Domokos cùng vợ lật xem $2000$ viên sỏi mà không gặp viên nào. Về sau ông và Péter Várkonyi chứng minh được là có vật như thế, và làm ra nó: chiếc Gömböc. Có loài rùa mai cao gần giống nó, nên khi bị lật ngửa thì tự lật sấp lại được.

*Nguồn: "The story of the Gömböc", Plus Magazine.*

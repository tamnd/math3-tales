---
title: Người đưa thư biến mất
form: 2
quote: "Tôi chưa bao giờ đến nhà số ba trễ. Tôi đã đến nhà số ba bao giờ đâu."
by: "Người đưa thư thứ hai, trả lời khiếu nại"
---

Ở nhà bà Weyla, muốn ngồi xuống đâu cũng phải hỏi trước, vì thứ gì cũng có thể là một mô hình. Chiếc ghế để chân là tòa thị chính. Đĩa đựng bơ là bản thiết kế một bể bơi, và ngay sáng đầu tiên Oliver đã phết mứt lên một mái nhà. Bà Weyla là kiến trúc sư, em gái bà Clara làm đèn, và ba người khách đang trọ nhà bà là Alice, Oliver và giáo sư Abel. Bà cũng có mái tóc hoa râm như chị, móng tay lúc nào cũng dính đất sét, và bà ít nói đến mức mỗi lần bà mở miệng cả nhà đều quay lại nhìn.

Trên chiếc bàn dài của bà có một chiếc cốc đất sét, một quả bóng, một chiếc nhẫn và một ngôi nhà búp bê ba phòng. Cô bé Alice đi thẳng đến chỗ chiếc cốc. Từ hôm ở bến cảng cô đã mang theo một câu hỏi. Dân xứ Topolia bảo rằng chiếc cốc đất sét và chiếc nhẫn là một, và có thể đi từ cái này sang cái kia mà không xé đất, cũng không dán đất. Làm thế nào được?

Bà Weyla nghĩ một lúc, lau tay, rồi chỉ ra ngoài cửa sổ. Muốn hỏi cách làm một việc sao cho không rách, trước hết phải biết rách là gì. Mà dưới phố lúc ấy, một chỗ rách đang đi ngang qua, vai đeo túi thư.

## Hai người đưa thư

Con phố bắt đầu từ một cái cổng vườn và chạy qua sáu ngôi nhà. Cửa nhà nào cũng có số, vì thư cần số nhà, nhưng ở Topolia chưa ai nghĩ đến việc đánh số quãng đất giữa hai cánh cửa. Oliver làm việc ấy bằng cái thước dây mang từ quê sang. Cổng là $0$, nhà đầu tiên là $1$, còn chỗ chính giữa nhà số 3 và nhà số 4 là $3{,}5$.

Phố có hai người đưa thư. Người thứ nhất đi từ 12 giờ trưa. Lúc 2 giờ ông đến nhà số 2, ngồi lên bờ tường ăn trưa tới 3 giờ, sau đó rảo bước, và 5 giờ thì tới nhà số 6. Người thứ hai cũng đi từ 12 giờ trưa và cũng đi đều như thế, có điều đôi giày của ông là mua của một người bán hàng xách va li. Trước nhà số 2 có một viên gạch đỏ. Đúng 2 giờ, chân ông vừa chạm viên gạch thì ông tắt phụt như ngọn đèn, và cũng đúng lúc ấy ông đứng trước nhà số 4 rồi đi tiếp.

![Hình 1. Hai người đưa thư trên cùng một con phố. Không ai từng thấy người thứ hai ở quãng giữa nhà số 2 và nhà số 4.](figs/01-vi.svg)

Ở nhà số 3 có một bà cụ mà thư từ toàn nằm trong túi người thứ hai. Bà tin rằng cả đời chưa ai viết thư cho mình.

::: {.verse}
**Bà cụ nhà số ba**

| Hai giờ nghe bước chân đi,
|     Tôi ra mở cửa, còn gì nữa đâu.
| Ngó sang thấy bác vuốt râu,
|     Thoắt thôi bác đã ở đầu nhà tư.
| Cô dì chắc có gửi thư,
|     Nhà tôi thì vẫn y như mọi ngày.
| Chẳng nhanh, chẳng chậm, lạ thay,
|     Đếm hai rồi bốn, bác này quên ba.
:::

Một quy tắc cho biết mỗi thời điểm người ấy ở đâu gọi là một **ánh xạ**. Ta viết $f:X\to Y$ khi mỗi điểm $x$ của $X$, ở đây là một thời điểm trong buổi chiều, ứng với một điểm $f(x)$ của $Y$, ở đây là một chỗ trên phố. Cuộc đi của mỗi người là một ánh xạ: cho một thời điểm, trả về một chỗ trên phố. Ánh xạ của người thứ nhất là $h$, và $h(1)=1$. Ánh xạ của người thứ hai là $q$, với $q(1{,}9)=1{,}9$ và $q(2)=4$. Hai người khác nhau ở đâu thì nhìn từ xa cũng biết. Nhưng viết điều đó ra thế nào?

"Ông ấy nhảy," Oliver nói. "Đang ở đây mà đã sang tận hai nhà bên kia, chẳng mất chút thời gian nào."

Đúng vậy, nhưng nói thế là phải nhờ đến thước dây của Oliver. Không có thước thì chẳng ai biết nhà số 4 cách xa nhà số 2. Ở Topolia, mỗi không gian chỉ mang theo một thứ, đó là danh sách các **tập mở**. Danh sách không nói hai chỗ cách nhau bao xa. Nó chỉ cho biết thế nào là một khoảng nhỏ quanh một điểm, và ta sẽ thấy rằng chỗ rách lộ ra chính vì thiếu khoảng nhỏ ấy. Trên một con phố hay trong một buổi chiều, một tập là mở nếu quanh mỗi điểm của tập, cả hai phía, đều còn một khoảng nhỏ vẫn thuộc tập ấy. (Ở cổng vườn và lúc 12 giờ trưa thì chỉ có một phía, và chỉ cần xét phía đó.) Ở những nơi lạ hơn, có khi chẳng có phía nào cả. Lúc ấy phải có người viết ra danh sách, như bà Weyla sẽ làm cho ngôi nhà búp bê. Nếu ánh xạ này làm rách cái gì, danh sách phải nhận ra.

## Hỏi xem ai đến

Alice chấm bút vào sơn xanh rồi tô một mảng phố, từ $3{,}5$ đến $4{,}5$, chừa lại hai đầu mút. Đó là một tập mở, và cô gọi mảng ấy là $V$. Cô không đi theo ai cả. Cô đứng cạnh mảng sơn và chỉ hỏi một câu: người đưa thư ở đây vào những lúc nào?

![Hình 2. Một mảng phố sơn xanh và các thời điểm dẫn vào đó. Mép đứt là mép không thuộc tập, mép liền là mép thuộc tập. Với người thứ hai, tập thời điểm bắt đầu đúng lúc 2 giờ, ngay trước đó không còn khoảng nào.](figs/02-vi.svg)

Người thứ nhất đi qua mảng sơn từ 3 giờ 45 đến 4 giờ 15, không kể hai đầu. Mỗi thời điểm ở giữa đều còn một khoảng nhỏ phía trước và một khoảng nhỏ phía sau, nên tập các thời điểm ấy là mở. Người thứ hai ở trong mảng sơn từ 2 giờ đến 2 giờ 30, không kể lúc 2 giờ 30. Nhưng chính lúc 2 giờ thì thuộc tập, vì khi ấy ông đứng ở nhà số 4. Trước đó một chút, dù một chút ấy ngắn đến đâu, ông vẫn còn bên nhà số 2, chẳng ở gần mảng sơn. Vậy ngay trước 2 giờ không còn khoảng nào thuộc tập. Tập ấy không mở, và vết rách bị bắt quả tang.

Tập tất cả các điểm được $f$ đưa vào $V$ gọi là **ảnh ngược** của $V$, viết là

$$f^{-1}(V)=\{x\in X: f(x)\in V\}.$$

Ánh xạ $f$ gọi là **liên tục** nếu $f^{-1}(V)$ mở trong $X$ với mọi tập mở $V$ của $Y$. Số $-1$ nhỏ không có nghĩa là ai đó đi ngược về được. Ký hiệu ấy chỉ nói rằng câu hỏi được đặt ra từ đầu bên kia.

Tô một mảng thì chưa đủ. Nếu Alice tô rộng hơn, từ $1{,}5$ đến $4{,}5$, thì người thứ hai ở trong mảng sơn từ 1 giờ 30 đến 2 giờ 30, một tập mở chẳng chê vào đâu được. Cả hai mép của vết rách đều nằm trong lớp sơn nên không ai thấy. Vì thế quy tắc mới đòi hỏi *mọi* tập mở. Muốn kết tội một người đưa thư, chỉ cần một mảng hỏng. Muốn tha bổng, thì không được có mảng nào hỏng.

## Sao không đi theo người ta?

Cách này nghe vòng vèo quá. Oliver muốn lấy một tập mở các thời điểm rồi xem người đưa thư ở đâu trong những lúc ấy. Cậu chọn quãng từ 2 giờ 15 đến 2 giờ 45 và chạy theo người thứ nhất, người chẳng làm rách gì. Cậu gặp ông ngồi trên bờ tường với chiếc bánh mì. Mọi thời điểm ấy đều đi vào một điểm duy nhất là $2$, mà tập chỉ có một điểm thì quanh điểm ấy chẳng còn khoảng nào. Theo cách thử của Oliver, cứ ăn trưa là rách.

![Hình 3. Người thứ nhất không làm gì sai, vậy mà thử theo chiều xuôi vẫn hỏng. Cả một khoảng thời gian mở đi vào một điểm.](figs/03-vi.svg)

Quay lại giữa đường cũng thế. Ai đi đến nhà số 3, sực nhớ quên một lá thư rồi vòng về, thì đã qua những chỗ trước $3$ và chính chỗ $3$, nhưng không qua chỗ nào sau đó. Đi theo chiều xuôi, chỉ cần người ta đổi ý là tập đã có thể có thêm một cái mép.

Còn một lý do nữa để hỏi ngược. Cứ coi mảng sơn như một lời dặn: ông ấy phải ở gần nhà số 4. Đáp lại là một quãng thời gian quanh thời điểm đang xét, suốt quãng ấy ông làm đúng lời dặn. Nơi đến đòi hẹp đến mấy, nơi đi vẫn phải tìm được một quãng như thế. Ta bảo "ông ấy không nhảy", nghĩa là: dù bắt ông đứng trong một mảng phố hẹp đến đâu, vẫn có một khoảng thời gian ông ở yên trong đó.

Có thể nói như vậy cho riêng một điểm. Ánh xạ $f$ **liên tục tại** $x$ nếu với mỗi tập mở $V$ chứa $f(x)$ có một tập mở $U$ chứa $x$ mà $f$ đưa cả $U$ vào $V$. Lúc $1$ giờ và lúc $3$ giờ, người đưa thư thứ hai không có lỗi gì. Lỗi duy nhất của ông nằm ở lúc $2$ giờ. Nếu ánh xạ tốt tại mọi điểm thì mỗi điểm của $f^{-1}(V)$ góp vào một tập mở nhỏ $U$ của mình. Không $U$ nào thò ra ngoài $f^{-1}(V)$, vì $f$ đưa cả $U$ vào $V$, và cũng không thiếu điểm nào, vì điểm nào cũng đã góp. Gộp lại, ta được đúng $f^{-1}(V)$, mà các tập mở gộp lại vẫn mở. Vậy ánh xạ liên tục tại mọi điểm thì liên tục. Ngược lại, giả sử ánh xạ liên tục. Khi ấy $f^{-1}(V)$ mở, và điểm nào trong đó cũng có thể lấy chính tập này làm $U$.

## Ngôi nhà không có gì xa

Từ đầu đến giờ trong túi Oliver vẫn có cái thước dây, và bạn đọc đa nghi có thể ngờ rằng danh sách kia chỉ là cái thước cải trang. Bà Weyla đẩy ngôi nhà búp bê ra giữa bàn.

Nhà có bếp $a$ với cửa ra vào, phía trên là chiếu nghỉ $b$, trên cùng là gác mái $c$. Búp bê thuê phòng ở đây, nhưng không ai ở được một chỗ mà mình không có lối lên. Ai thuê chiếu nghỉ phải thuê cả bếp, còn ai thuê gác mái thì phải lấy cả nhà. Những tập phòng thuê được là $\varnothing$ (không thuê gì), $\{a\}$, $\{a,b\}$ và $\{a,b,c\}$. Bốn tập ấy là các tập mở. Gộp hai tập lại, hay lấy phần chung của hai tập, ta lại được một trong bốn tập, đúng như một danh sách tập mở phải thế.

![Hình 4. Ngôi nhà búp bê và bốn tập mở của nhà. Thuê riêng bếp thì được, thuê riêng chiếu nghỉ thì không.](figs/04-vi.svg)

Có ba con búp bê, mỗi con ở một phòng. Một ánh xạ từ ngôi nhà đến chính ngôi nhà ấy cho biết đêm nay con nào ngủ ở đâu. Alice thử ba đêm. Với mỗi tập mở, cô hỏi những con nào đến đó, rồi xem phòng của các con ấy có làm thành một tập mở không.

| Đêm nay $a$, $b$, $c$ ngủ ở | ai đến $\{a\}$ | ai đến $\{a,b\}$ | ai đến cả nhà | liên tục? |
|---|---|---|---|---|
| $b$, $a$, $c$ | $\{b\}$ | $\{a,b\}$ | $\{a,b,c\}$ | không |
| $a$, $a$, $b$ | $\{a,b\}$ | $\{a,b,c\}$ | $\{a,b,c\}$ | có |
| $a$, $c$, $c$ | $\{a\}$ | $\{a\}$ | $\{a,b,c\}$ | có |

Đêm đầu, búp bê ở bếp và búp bê ở chiếu nghỉ chỉ đổi chỗ cho nhau, lịch sự hết mức. Thế mà vẫn rách, vì $\{b\}$ không có trong danh sách. Đêm cuối, búp bê ở chiếu nghỉ leo hẳn lên gác mái mà chẳng có gì rách. Búp bê leo bao nhiêu bậc thang không quan trọng. Chỉ có danh sách quyết định.

Có 27 cách cho ba con búp bê đi ngủ, và 10 cách trong số đó liên tục. Đó là những cách mà không con nào vượt con nào trên cầu thang.

![Hình 5. Hai đêm trong nhà búp bê. Đêm thứ nhất hai mũi tên cắt nhau, và chỉ riêng búp bê ở chiếu nghỉ xuống bếp.](figs/05-vi.svg)

## Oliver cứu người đưa thư

Thấy mọi sự đều tùy ở danh sách, Oliver đâm thương người đưa thư thứ hai. Cậu lấy danh sách của buổi chiều và ghi thêm vào đó tất cả các tập thời điểm có thể có. Giờ thì một thời điểm đứng riêng cũng là tập mở. Quãng từ 2 giờ đến 2 giờ 30, với cái mép cứng ở đầu, cũng là tập mở, và người đưa thư thứ hai thành ra liên tục.

"Đúng là liên tục," giáo sư Abel nói. "Mà giả sử mỗi lúc ông ấy ở một thành phố khác nhau thì cũng vẫn liên tục."

Ông nói phải. Nếu mọi tập con của $X$ đều mở (**tô pô rời rạc**) thì không ánh xạ nào bị loại. Ở đầu bên kia cũng vậy. Nếu con phố chỉ có hai tập mở, tập rỗng và cả con phố (**tô pô tầm thường**), thì câu trả lời chỉ có thể là "không lúc nào" hoặc "suốt buổi chiều", và cả hai đều mở. Một kỳ thi mà ai cũng đỗ thì chẳng cho ta biết gì về ai. Một ánh xạ, xét riêng một mình, không liên tục cũng không rách. Phải nói là liên tục *từ* danh sách này *đến* danh sách kia.

| Tập mở của buổi chiều | Tập mở của con phố | Người đưa thư thứ hai |
|---|---|---|
| như thường lệ | như thường lệ | rách lúc 2 giờ |
| tất cả các tập | như thường lệ | liên tục, như mọi ánh xạ khác |
| như thường lệ | chỉ có $\varnothing$ và cả con phố | liên tục, như mọi ánh xạ khác |

## Con đường đã đi

![Hình 6. Cách thử một ánh xạ.](figs/06-vi.svg)

Không ai phải tô phố đến hết đời. Tập mở nào của con phố cũng là hợp của những khoảng mở, và các thời điểm dẫn vào một hợp chính là hợp của các thời điểm dẫn vào từng phần. Vậy chỉ cần thử các khoảng mở, và nói chung là thử các tập của một **cơ sở**, tức bộ gạch nhỏ dùng để xây mọi tập mở mà Chương 1 đã kể. Cũng có thể thử bằng **tập đóng**, là tập mà phần còn lại mở. Quãng phố từ cổng đến nhà số 2, lấy cả hai đầu, là một tập đóng: phần còn lại bắt đầu từ sau nhà số 2, và chỗ nào ở đó cũng còn một khoảng nhỏ cả hai phía. Ai không đến $V$ thì đến phần còn lại, nên ảnh ngược của bên này mở thì ảnh ngược của bên kia đóng.

Alice sơn quy tắc lên mặt sau cổng vườn cho hai người đưa thư đọc.

::: {.verse}
**Viết sau cổng vườn**

| Đừng chạy theo người ta,
| Lúc ngồi, lúc đi vội.
| Tô một mảng xanh rồi
| Đứng bên mà chờ đợi.
|
| Rồi hỏi chiếc đồng hồ:
| Giờ nào người bước tới?
| Hai bên còn khoảng trống
| Thì tô sang mảnh mới.
|
| Một mảnh tốt chưa đủ,
| Vết rách khéo nằm im.
| Mảnh to rồi mảnh nhỏ,
| Mảnh nào cũng phải tìm.
:::

Còn chuyện chiếc cốc thì vẫn sót lại một chữ trong câu hỏi. Người thứ nhất dồn cả một giờ đồng hồ vào một điểm, và phép thử không hề phản đối. Ánh xạ liên tục không được xé, nhưng ép hay dán thế nào tùy ý. Muốn cấm cả dán thì phải đòi hỏi thêm, và truyện 2.3 sẽ làm việc ấy.

Trước mắt có chuyện gấp hơn. Alice nhẩm xem một ngày ở Topolia gồm những gì: người đi lại, kim đồng hồ quay, bột nở. Mỗi thứ là một ánh xạ, và không gian nào cũng có nhiều tập mở đến mức sơn xanh chẳng đủ mà tô. Chẳng lẽ cứ gặp một ánh xạ mới lại phải thử lại từ đầu?

## Bí mật toán học

> Cho $X$ và $Y$ là hai không gian tô pô và $f:X\to Y$ là một ánh xạ.
>
> **Liên tục:** $f^{-1}(V)$ mở trong $X$ với mọi tập mở $V$ của $Y$.
>
> **Bốn cách nói.** Các mệnh đề sau cùng đúng hoặc cùng sai:
>
> 1. $f$ liên tục.
> 2. $f^{-1}(F)$ đóng trong $X$ với mọi tập đóng $F$ của $Y$.
> 3. $f$ liên tục tại mọi điểm $x$: với mỗi tập mở $V$ chứa $f(x)$ có một tập mở $U$ chứa $x$ sao cho $f(U)\subseteq V$.
> 4. $f^{-1}(B)$ mở với mọi tập $B$ thuộc một cơ sở của $Y$.
>
> **Hai đầu mút:** nếu $X$ có tô pô rời rạc hoặc $Y$ có tô pô tầm thường thì mọi ánh xạ $X\to Y$ đều liên tục.

Cách đọc các ký hiệu: $\{x\in X: f(x)\in V\}$ là tập tất cả các $x$ của $X$ mà $f(x)$ nằm trong $V$. Tập $f(U)$ là **ảnh** của $U$, gồm mọi chỗ mà $f$ đưa các điểm của $U$ tới, còn $\subseteq$ nghĩa là "là một phần của". Ở dòng 3, nhiều sách nói **lân cận** thay cho tập mở. Lân cận của $x$ là tập bất kỳ chứa một tập mở có $x$ ở trong. Chứng minh dựa vào một điều: ảnh ngược tôn trọng mọi phép toán trên tập hợp.

$$\begin{aligned}f^{-1}\Bigl(\bigcup_i V_i\Bigr)&=\bigcup_i f^{-1}(V_i),\\ f^{-1}\Bigl(\bigcap_i V_i\Bigr)&=\bigcap_i f^{-1}(V_i),\\ f^{-1}(Y\setminus V)&=X\setminus f^{-1}(V).\end{aligned}$$

Ở đây $\bigcup$ gộp các tập lại, $\bigcap$ giữ phần chung, còn $Y\setminus V$ là tất cả những gì của $Y$ nằm ngoài $V$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ảnh ngược $f^{-1}(V)$ | Alice đứng đợi bên mảng sơn xanh | Hỏi xem ai đến |
| Ánh xạ liên tục | Nơi đến đòi hẹp đến mấy, nơi đi vẫn có một quãng đáp ứng | Nói "không rách" mà không cần thước |
| Không thử bằng ảnh | Người đưa thư ngồi ăn trưa | Tránh một phép thử loại cả ánh xạ tốt |
| Chỉ cần danh sách | Những con búp bê trên cầu thang | Thử ánh xạ ở nơi không có xa gần |
| Liên tục tại một điểm | 2 giờ, và chỉ lúc 2 giờ | Tìm ra chỗ rách |
| Tô pô rời rạc, tô pô tầm thường | Oliver cứu người đưa thư | Thấy rằng danh sách cũng quyết định |

## Thử nghĩ xem

1. Alice tô ba mảng phố khác, mảng nào cũng chừa hai đầu mút: từ $0$ đến $1$, từ $3$ đến $5$, và từ $4$ đến $6$. Mảng nào bắt được người đưa thư thứ hai?
2. Một cửa hàng chỉ có hai gian, $0$ và $1$, với các tập mở là $\varnothing$, $\{1\}$ và $\{0;1\}$. Có bốn ánh xạ từ cửa hàng đến chính cửa hàng ấy. Những ánh xạ nào liên tục?
3. Hãy thử người đưa thư thứ hai bằng một tập đóng: quãng phố từ cổng đến nhà số 2, lấy cả hai đầu. Bạn thấy gì?

::: {.answers}
**Lời giải.** 1. Chỉ có mảng thứ hai. Ông ở đó từ 2 giờ đến 3 giờ, kể cả lúc 2 giờ. Ở mảng đầu ông có mặt từ 12 giờ trưa đến 1 giờ, không kể hai đầu. Ở mảng cuối ông có mặt từ 2 giờ đến 4 giờ, không kể hai đầu, vì nhà số 4 không thuộc mảng sơn, nên vết rách vẫn giấu được mình. 2. Ba ánh xạ: ánh xạ để nguyên mọi thứ tại chỗ, và hai ánh xạ đưa cả hai gian về một gian. Phép đổi chỗ thì hỏng, vì chỉ có $0$ đi đến $1$, mà $\{0\}$ không mở. 3. Ông ở đó từ 12 giờ trưa đến trước 2 giờ, còn đúng 2 giờ thì ông đã ở nhà số 4. Tập thời điểm này không đóng, vì phần còn lại không mở: phần ấy bắt đầu từ đúng 2 giờ, và ngay trước 2 giờ không còn khoảng nào thuộc phần ấy. Vết rách lại bị bắt.
:::

## Ghi chú lịch sử

**Từ một điểm đến mọi tập.** Cuốn sách năm 1914 của Felix Hausdorff đặt ra quy tắc cho những không gian không có thước đo. Trong sách, ông định nghĩa ánh xạ liên tục tại một điểm: với mỗi lân cận của chỗ mà $a$ đi tới, phải có một lân cận của $a$ có ảnh nằm gọn bên trong. Hai trang sau là một định lý. Ánh xạ liên tục khi và chỉ khi mỗi tập mở ở nơi đến có ảnh ngược mở, hoặc mỗi tập đóng có ảnh ngược đóng. Vậy hai cách hỏi của Alice, hỏi về lúc 2 giờ hay hỏi về cả mảng sơn, đứng trong cùng một chương sách. Ngày nay nhiều cuốn sách bắt đầu ngay từ định lý ấy và gọi đó là định nghĩa.

*Nguồn: F. Hausdorff, Grundzüge der Mengenlehre, Veit, Leipzig 1914, chương IX, § 1, trang 359 và 361.*

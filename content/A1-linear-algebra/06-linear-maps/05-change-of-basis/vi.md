---
title: Một cánh cổng, hai lời tả
form: 2
---

Giáo sư Abel đọc hai bản vẽ, giơ lên soi trước đèn, rồi hỏi lúc vẽ thì hai người thợ ngồi ở góc nào của xưởng.

Câu hỏi thật lạ, nhưng ông Edmund trả lời được ngay, vì chính ông trả tiền mua đồ đạc cho xưởng ấy. Người thợ thứ nhất ngồi ghế, lưng tựa vào tường. Người thứ hai nằm võng mà vẽ, và cái võng mắc chéo từ góc phòng này sang góc phòng kia. Cả hai đo cùng một cánh cổng. Đây là hai bản vẽ:

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\qquad\text{và}\qquad B=\begin{pmatrix}3&0\\0&1\end{pmatrix}$$

Oliver thử luôn. Cậu đưa mũi tên $(3,1)$ vào bản thứ nhất, được $(7,5)$. Cậu đưa $(3,1)$ vào bản thứ hai, được $(9,1)$. "Hai kết quả thì là hai cổng," cậu nói, "mà mình mới trả tiền có một." Ông Edmund hớn hở ngồi vào bàn viết thư.

Có đúng thế không? Một mũi tên qua một cánh cổng mà ra được hai chỗ khác nhau sao?

## Một mũi tên, hai cặp số

Alice trèo lên võng nằm thử. Từ đó nhìn xuống, sàn nhà trông khác hẳn. Người nằm võng không đếm bước sang phải và bước lên trước. Bước thứ nhất của anh ta đi dọc theo võng, bước thứ hai đi ngang qua võng. Trên sàn, hai bước ấy là hai mũi tên $\mathbf b_1=(1,1)$ và $\mathbf b_2=(1,-1)$. Chúng cũng là một cơ sở, chẳng kém gì cơ sở nào.

Bây giờ lấy mũi tên mà người ngồi bên tường gọi là $(3,1)$. Từ trên võng, nó là $2$ bước dọc và $1$ bước ngang, vì

$$2\,(1,1)+1\,(1,-1)=(3,1)$$

![Hình 1. Cùng một mũi tên trên sàn. Từ bên tường thì đếm được 3 và 1, từ trên võng thì đếm được 2 và 1.](figs/01-vi.svg)

Mũi tên không hề nhúc nhích. Chỉ có con số là khác, vì con số đếm số bước, mà hai người bước theo hai kiểu. Oliver nhầm đúng ở chỗ ấy: cậu đưa cho hai bản vẽ cùng một cặp số, thành ra đưa hai mũi tên khác nhau. Theo cách đếm trên võng, $(3,1)$ là $3(1,1)+(1,-1)$, tức là mũi tên $(4,2)$ trên sàn.

::: {.verse}
**Nằm võng**

| Người ngồi tựa vách đếm ra:
| "Sang ngang ba bước, lên là một thôi."
| Người trên võng cũng xen lời:
| "Theo tôi hai dọc, và rồi một ngang."
| Cãi nhau đến lúc đèn vàng,
| Mũi tên nằm đó, chẳng màng ai hơn.
:::

Vậy phải dịch trước rồi mới so sánh. Bản vẽ trên võng cần cặp số của võng là $(2,1)$, và nó trả lời $(6,1)$. Câu trả lời ấy cũng theo cách đếm trên võng. Trên sàn, đó là $6(1,1)+1(1,-1)=(7,5)$, đúng chỗ mà bản thứ nhất đã chỉ. Một cổng, một mũi tên, một kết quả. Ông Edmund xé lá thư.

| | Từ bên tường | Từ trên võng |
|---|---|---|
| Mũi tên đi vào | $(3,1)$ | $(2,1)$ |
| Bản vẽ | $A$ | $B$ |
| Mũi tên đi ra | $(7,5)$ | $(6,1)$ |

## Người phiên dịch

Việc phiên dịch cũng ghi lại được bằng một ma trận. Ta viết hai mũi tên của võng thành hai cột, theo cách đếm của người ngồi bên tường:

$$P=\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad P\begin{pmatrix}2\\1\end{pmatrix}=\begin{pmatrix}3\\1\end{pmatrix}$$

Đây là **ma trận chuyển cơ sở**. Nó nhận số của võng và cho ra số của tường. Nhiều người tưởng ngược lại, vì thấy trong ma trận ghi các mũi tên của võng. Nhưng thử xem nó làm gì: nó lấy mũi tên thứ nhất của võng ngần này lần, mũi tên thứ hai ngần kia lần, rồi cho biết ta đang đứng chỗ nào trên sàn.

Để dịch ngược lại, ta cần ma trận nghịch đảo $P^{-1}$, là ma trận xóa đi việc mà $P$ đã làm. Ở đây nó lấy nửa tổng và nửa hiệu hai con số của tường. Từ $(3,1)$ nó cho $\frac{3+1}{2}=2$ và $\frac{3-1}{2}=1$.

Giờ thì không cần ra chỗ cánh cổng cũng làm được bản vẽ này từ bản vẽ kia. Bắt đầu bằng số của võng. Dùng $P$ dịch sang số của tường. Để bản vẽ thứ nhất $A$ làm việc của mình. Dùng $P^{-1}$ dịch câu trả lời trở lại. Ma trận nào làm trước thì đứng bên phải, nên

$$B=P^{-1}AP$$

![Hình 2. Hai lối đi từ cặp số trên võng của mũi tên đến cặp số trên võng của kết quả. Cả hai đều tới (6, 1).](figs/02-vi.svg)

Người phiên dịch cũng làm như vậy khi khách lạ vào một thị trấn mua bánh mì. Câu hỏi được dịch sang tiếng ở đó, bà hàng bánh trả lời bằng tiếng của bà, rồi câu trả lời được dịch lại cho khách. Trong lò vẫn chỉ có một ổ bánh.

## Nằm võng để làm gì

Hãy nhìn lại bản vẽ thứ hai. Mấy số $0$ trong đó cho ta biết nhiều điều. Bước dọc theo võng đi ra dài gấp ba, vẫn theo hướng cũ. Bước ngang qua võng đi ra y như lúc vào. Cả cánh cổng chỉ có thế, liếc qua là biết. Trong bản vẽ thứ nhất, hai hướng trộn vào nhau, nhìn vào khó mà đoán ra.

![Hình 3. Hai bước của tường đi ra đều đổi hướng. Hai bước của võng vẫn giữ hướng của mình.](figs/03-vi.svg)

Làm thế còn đỡ tốn công. Giả sử có mười cánh cổng như vậy đứng thành hàng. Ngồi bên tường thì phải dùng ma trận $A$ mười lần. Nằm trên võng thì chỉ việc nhân số thứ nhất với $3$ mười lần, còn số thứ hai để yên. Vậy $(2,1)$ thành $(2\cdot 59\,049,\ 1)$, vì $3^{10}=59\,049$. Sau đó dịch một lần, và mũi tên là $(118\,099,\ 118\,097)$.

Nhiều khi ta đi theo chiều ngược lại: cơ sở tốt thì thấy ngay, còn cái cần tìm là bản vẽ theo tường. Trong tiệm may có một tấm gương đặt chéo theo đường $y=2x$. Gương làm gì với một mũi tên? Mũi tên $(1,2)$ nằm dọc theo gương nên giữ nguyên. Mũi tên $(-2,1)$ vuông góc với gương nên bị quay ngược lại. Theo cơ sở này, ma trận chỉ có $1$ và $-1$ trên đường chéo, còn lại toàn số $0$. Bây giờ $P$ có hai cột $(1,2)$ và $(-2,1)$, và đường đi từ $B$ trở về $A$ là $A=PBP^{-1}$. Kết quả là

$$A=\frac15\begin{pmatrix}-3&4\\4&3\end{pmatrix}$$

Những con số này thì khó mà đoán được. Ta có thể thử lại với mũi tên $(1,2)$: $\frac15(-3+8,\ 4+6)=(1,2)$.

![Hình 4. Tấm gương đặt chéo. Mũi tên nằm dọc theo gương giữ nguyên, mũi tên vuông góc với gương quay ngược lại.](figs/04-vi.svg)

Không phải cổng nào cũng có một chiếc võng tốt như thế. Cổng quay một phần tư vòng không giữ nguyên hướng nào của mặt phẳng, nên chẳng biết phải mắc võng dọc theo hướng nào. Chương 8 sẽ đi tìm những chiếc võng tốt và nói rõ khi nào thì có.

## Hai bản vẽ giống nhau mà không phải một cổng

Hai ma trận vuông $A$ và $B$ có $B=P^{-1}AP$ được gọi là **đồng dạng**. Chúng là hai bản vẽ của cùng một cánh cổng, vẽ từ hai chỗ ngồi. Có gì nhìn thấy được ở cả hai bản? Ông Edmund lấy kính lúp ra so:

| | Bản $A$ | Bản $B$ | So sánh |
|---|---|---|---|
| Từng con số | $2,1,1,2$ | $3,0,0,1$ | khác |
| Tổng trên đường chéo | $2+2=4$ | $3+1=4$ | bằng nhau |
| Hạng | $2$ | $2$ | bằng nhau |

Tổng các số trên đường chéo từ góc trên bên trái xuống góc dưới bên phải gọi là **vết**. Hai ma trận đồng dạng luôn có vết bằng nhau, và hạng cũng bằng nhau. Với hạng thì lý do rất ngắn: hạng đếm số hướng đi ra, mà số hướng ấy là chuyện của cánh cổng, không phải chuyện của tờ giấy. Với vết thì có một quy tắc nhỏ: vết của $XY$ bằng vết của $YX$, vì cả hai cùng là tổng của những tích như nhau. Vậy chữ $P$ ở bên phải có thể đi vòng sang bên trái, gặp $P^{-1}$ ở đó, và hai bên triệt tiêu nhau.

Ông Edmund định xếp mọi bản vẽ cùng vết, cùng hạng vào một ngăn, coi như một cổng. Alice đặt lên bàn hai bản:

$$I=\begin{pmatrix}1&0\\0&1\end{pmatrix}\qquad\text{và}\qquad N=\begin{pmatrix}1&1\\0&1\end{pmatrix}$$

Cả hai có vết $2$ và hạng $2$. Cổng thứ nhất để mọi thứ đứng yên, và nằm trên chiếc võng nào mà nhìn thì cũng thấy như vậy: $P^{-1}IP=I$. Cổng thứ hai đưa $(0,1)$ tới $(1,1)$. Vậy đây là hai cánh cổng. Vết khác nhau hoặc hạng khác nhau thì chắc chắn là hai cổng. Còn khi cả hai đều bằng nhau thì ta chưa biết được gì.

![Hình 5. Hai ma trận cùng có vết 2 và hạng 2, nhưng chỉ một cổng làm hình vuông xê dịch.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Tường, võng và lối đi giữa hai bên.](figs/06-vi.svg)

Hóa đơn ghi đúng. Có một cánh cổng và hai bản vẽ, bản nào cũng đúng theo cách đếm của mình. Ông Edmund ghim hai bản cạnh nhau lên tường, để $P$ ở giữa, còn Alice viết thêm bên dưới:

::: {.verse}
**Người phiên dịch**

| Dịch số sang tiếng tường,
| Cho đi qua bản vẽ,
| Rồi dịch về tiếng võng,
| Không lạc đường đâu nhé.
|
| Hai bản chẳng giống nhau
| Vẫn là một cổng đấy.
| Còn vết mà lệch nhau
| Thì hai cổng, rõ vậy.
:::

Tối hôm ấy, phòng giữ áo của gian nhà treo đầy áo khoác, chiếc nào cũng đính một tấm vé. Áo khoác đâu phải là vé. Thế mà ông Edmund ngồi yên trên ghế, chỉ nhìn vé, vẫn trông được cả phòng áo. Có khi nào cả một thế giới lại là một thế giới khác cải trang không?

## Bí mật toán học

> **Ma trận chuyển cơ sở.** Cho $\mathbf b_1,\ldots,\mathbf b_n$ là một cơ sở mới của một không gian đang dùng một cơ sở cũ. Ma trận $P$ có các cột là những vector của cơ sở mới, viết theo tọa độ cũ. Nếu $\mathbf c$ là cột tọa độ mới của một vector và $\mathbf x$ là cột tọa độ cũ của nó thì $\mathbf x=P\mathbf c$ và $\mathbf c=P^{-1}\mathbf x$.
>
> **Ma trận đổi thế nào.** Nếu một ánh xạ tuyến tính từ không gian ấy đến chính nó có ma trận $A$ trong cơ sở cũ, thì trong cơ sở mới nó có ma trận $B=P^{-1}AP$.
>
> **Ma trận đồng dạng.** Hai ma trận vuông $A$ và $B$ đồng dạng nếu $B=P^{-1}AP$ với một ma trận khả nghịch $P$ nào đó. Hai ma trận đồng dạng có cùng vết và cùng hạng. Điều ngược lại không đúng.

$P^{-1}$ đọc là "$P$ nghịch đảo". Đó là ma trận xóa đi việc mà $P$ làm, và ở đây nó tồn tại vì mỗi vector viết được theo cả hai cơ sở, mỗi bên đúng một cách. Khả nghịch nghĩa là có đường trở về như thế. Nếu ánh xạ đi từ một không gian sang một không gian khác thì mỗi bên có cơ sở riêng và cần người phiên dịch riêng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tọa độ mới | Một mũi tên nhìn từ bên tường và từ trên võng | Phân biệt mũi tên với các con số của nó |
| $P$ | Hai mũi tên của võng làm hai cột | Đổi số mới ra số cũ |
| $P^{-1}AP$ | Dịch đi, bà hàng bánh trả lời, dịch về | Có bản vẽ theo cơ sở khác |
| Cơ sở hợp với cổng | Chiếc võng mà cổng chỉ kéo dài dọc theo nó | Thấy cổng làm gì, và lặp lại nhiều lần mà ít tốn công |
| Vết và hạng | Thứ mà hai bản vẽ cùng có | Chứng tỏ hai cổng khác nhau |
| Cùng vết, cùng hạng | Một hình vuông đứng yên, một hình vuông bị xô nghiêng | Nhớ rằng vết bằng nhau chưa chứng tỏ được gì |

## Thử nghĩ xem

1. Một cơ sở mới gồm $(2,1)$ và $(1,1)$. Mũi tên mà người bên tường gọi là $(3,4)$ có tọa độ mới là gì?
2. Người thợ thứ hai mua một chiếc võng dài gấp đôi và đếm bằng những bước dài gấp đôi. Các con số của một mũi tên thay đổi thế nào, và bản vẽ cánh cổng của anh ta thay đổi thế nào?
3. $\begin{pmatrix}1&0\\0&2\end{pmatrix}$ và $\begin{pmatrix}1&0\\0&3\end{pmatrix}$ có thể là hai bản vẽ của cùng một cánh cổng không?

::: {.answers}
**Lời giải.** 1. Cần có $c_1(2,1)+c_2(1,1)=(3,4)$, tức là $2c_1+c_2=3$ và $c_1+c_2=4$. Lấy hiệu thì được $c_1=-1$, từ đó $c_2=5$. 2. Cả hai bước dài gấp đôi thì mọi con số của mũi tên còn một nửa, vì cần ít bước hơn. Bản vẽ không đổi. Các con số trước cổng và sau cổng cùng giảm một nửa, còn bước dọc theo võng vẫn đi ra dài gấp ba. 3. Không. Hai vết là $3$ và $4$, mà ma trận đồng dạng thì phải có vết bằng nhau.
:::

## Ghi chú lịch sử

**Vẫn một toán tử ấy.** Khi ma trận còn mới, không phải ai cũng thấy rằng ma trận và cánh cổng là hai thứ. Năm 1891, trong một bài báo, Carvallo nói gọn trong một câu: nếu đổi hệ tọa độ, ta được "một ma trận khác để biểu diễn cùng một hàm vector, nhưng vẫn là toán tử ấy". Toán tử là từ dùng ở đó cho thứ mà ta gọi là cánh cổng. Ma trận là tờ giấy người thợ mang về nhà, và nó tùy vào chỗ anh ta ngồi.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Các không gian tuyến tính trừu tượng", kho tư liệu lịch sử toán học MacTutor.*

**Con tàu không có người phiên dịch.** Ngày 23 tháng 9 năm 1999, tàu Mars Climate Orbiter đến Sao Hỏa rồi mất tín hiệu. Ban điều tra tìm ra rằng một tệp dữ liệu ghi các con số theo pound-giây, trong khi chương trình đọc tệp ấy lại chờ các con số theo newton-giây. Hai đơn vị này chênh nhau $4{,}45$ lần. Theo dự định, tàu bay qua hành tinh ở độ cao $226$ kilômét. Về sau người ta ước tính nó chỉ còn cách mặt đất $57$ kilômét. Các con số không sai, chỉ bị đọc theo loại bước khác, y như Oliver đem số của tường đưa cho bản vẽ trên võng.

*Nguồn: Ban điều tra sự cố Mars Climate Orbiter, Báo cáo giai đoạn I, NASA, 10 tháng 11 năm 1999.*

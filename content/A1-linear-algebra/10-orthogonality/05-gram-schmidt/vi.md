---
title: Chỉnh lại những con đường xiên
form: 2
quote: "Thanh thứ tư: đã bớt hai cái bóng, còn lại số 0. Mời chủ gỗ đến nhận lúc nào cũng được."
by: "Biên lai của xưởng bác William"
---

Ba thanh gỗ tần bì dựng ở góc xưởng của bác William, thanh nọ ngả vào thanh kia như ba ông khách ra về sau cùng của một đám cưới.

Gỗ này để dựng cái lán mới sau tháp đồng hồ, hai thanh làm xà mái, thanh thứ ba làm cột cờ. Hai thanh xà mái cũng ngả vào nhau, mà từ sau vụ con chim sẻ thì ai cũng biết như thế tốn công ra sao: không được cộng hình chiếu, và cứ mỗi con chim sẻ lại phải giải một hệ phương trình. Vì vậy cô bé Alice và cậu bạn Oliver tới hỏi bác William xem có chỉnh được những thanh xà xiên cho vuông góc không.

"Cái gì bác cũng chỉnh được," bác William nói. "Nhưng cái lán phải đứng nguyên chỗ cũ. Theo xà cũ tới được những đâu thì theo xà mới cũng phải tới được đủ những nơi ấy. Và hễ bác bớt đi cái gì là bác viết biên lai cái ấy."

Chuyện biên lai thì bây giờ mới có. Từ vụ hai tờ giấy chứng nhận bên bờ ao, bác không tin việc gì mà không có giấy tờ.

![Hình 1. Ba thanh gỗ chung một góc. Thanh nào cũng dài $\sqrt2$, tích của hai thanh bất kỳ bằng 1, nên cosin bằng ½ và hai thanh nào cũng hợp với nhau góc 60 độ. Tờ giấy ép không gian cho phẳng nên ba góc trông không bằng nhau.](figs/01-vi.svg)

## Thanh thứ nhất và thanh thứ hai

Bác bắt đầu với hai thanh nhỏ hơn, đặt nằm trên bàn thợ: $\mathbf a_1=(2;1)$ và $\mathbf a_2=(1;3)$. Tích của chúng là $2+3=5$ chứ không phải $0$, vậy là chúng xiên.

Thanh thứ nhất để nguyên. Một thanh đứng một mình thì không thể xiên, vì có gì đâu mà ngả vào. Thanh thứ hai gồm hai phần, như ta đã biết từ chuyện ngọn tháp: hình chiếu lên thanh thứ nhất, và phần còn lại vuông góc với thanh ấy. Thanh gỗ xiên là do cái hình chiếu ấy, nên bác William bớt nó đi. Không cái cưa nào cưa được hình chiếu ra khỏi thanh gỗ, nhưng đầu thanh gỗ thì đẩy được. Bác đẩy đầu thanh thứ hai lùi lại theo hướng của thanh thứ nhất, đúng một đoạn bằng hình chiếu, rồi cưa phần gỗ thừa ra. Hình chiếu ấy là

$$\frac{\langle\mathbf a_1,\mathbf a_2\rangle}{\langle\mathbf a_1,\mathbf a_1\rangle}\,\mathbf a_1=\frac55\,\mathbf a_1=(2;1),$$

vừa đúng một lần thanh thứ nhất. Đầu thanh gỗ chuyển từ $(1;3)$ tới $\mathbf u_2=(1;3)-(2;1)=(-1;2)$. Tích với thanh thứ nhất bây giờ là $-2+2=0$.

![Hình 2. Thanh thứ hai gồm hình chiếu và phần còn lại, hai phần vuông góc với nhau. Mũi tên chỉ có hướng và độ dài, nên phần còn lại vẽ dời về góc 0 cũng được: đó chính là thanh mới.](figs/02-vi.svg)

Bác William viết biên lai: "Thanh thứ hai: đã bớt một lần thanh thứ nhất." Alice nhìn tờ biên lai hồi lâu rồi thấy yên tâm về cái lán. Tờ giấy ấy nói rằng $\mathbf a_2=\mathbf u_2+1\,\mathbf a_1$, nên ai có hai thanh mới đều ghép lại được thanh cũ, và cái gì pha được từ hai thanh cũ thì cũng pha được từ hai thanh mới. Đọc ngược lại thì tờ biên lai nói rằng $\mathbf u_2=\mathbf a_2-1\,\mathbf a_1$, nên chiều kia cũng đúng. Hai cặp sinh ra cùng một không gian con, nghĩa là pha từ cặp nào cũng tới được đúng những điểm ấy.

![Hình 3. Cùng một điểm, tới bằng hai cách: theo hai thanh cũ và theo hai thanh mới.](figs/03-vi.svg)

Trong khi đó Oliver làm từ đầu bàn bên kia. Cậu giữ thanh $(1;3)$ và bớt đi hình chiếu của thanh $(2;1)$ lên thanh ấy. Hình chiếu bằng nửa thanh $(1;3)$, và cậu được $(2;1)-(0{,}5;\ 1{,}5)=(1{,}5;\ -0{,}5)$. Cặp của cậu trông khác cặp của bác William, nhưng cũng vuông góc, và cũng tới được đúng những điểm ấy.

| Thanh giữ nguyên | Thanh kia bớt đi | Còn lại |
|---|---|---|
| (2; 1) | nguyên một (2; 1) | (−1; 2) |
| (1; 3) | nửa (1; 3) | (1,5; −0,5) |

![Hình 4. Hai thứ tự cho hai bộ khung. Khung nào cũng có góc vuông và cũng phủ kín cùng một mặt phẳng.](figs/04-vi.svg)

Vậy một cặp thanh không chỉ có một bộ khung vuông góc. Kết quả tùy vào thanh nào được giữ trước, nên muốn người khác làm ra đúng khung ấy thì phải dặn cả thứ tự.

## Bớt hình chiếu lên thanh nào?

Giờ đến ba thanh lớn, $\mathbf a_1=(1;1;0)$ và $\mathbf a_2=(0;1;1)$ để làm mái, $\mathbf a_3=(1;0;1)$ để treo cờ. Thanh thứ nhất để nguyên. Thanh thứ hai bớt đi nửa thanh thứ nhất, còn $\mathbf u_2=(-\tfrac12;\tfrac12;1)$. Sắp đến giờ ăn trưa, Oliver nhận làm nốt thanh thứ ba một mình. Cậu bớt hình chiếu lên $\mathbf a_1$, là $\tfrac12\mathbf a_1$, rồi bớt hình chiếu lên $\mathbf a_2$, là $\tfrac12\mathbf a_2$. Còn lại $(\tfrac12;-1;\tfrac12)$. Cậu dựng thanh gỗ lên, treo cái mũ thay cho lá cờ, và cái mũ tuột xuống đất.

Tích với thanh thứ nhất là $-\tfrac12$. Lúc trước thanh gỗ ngả về một phía, bây giờ thì ngả sang phía kia.

Sai ở đâu? Trong thanh cũ $\mathbf a_2$ vẫn còn một mẩu của thanh thứ nhất. Bớt đi một phần của $\mathbf a_2$ là lại bớt thêm một ít $\mathbf a_1$ nữa. Còn thanh $\mathbf u_2$ đã chỉnh thì vuông góc với $\mathbf a_1$: tích với $\mathbf a_1$ bằng $0$, và mọi bội số của $\mathbf u_2$ cũng vậy. Bớt đi bao nhiêu lần $\mathbf u_2$ cũng được, tích với thanh thứ nhất không đổi. Cho nên phải bớt hình chiếu lên những thanh đã chỉnh xong, đừng đụng đến thanh cũ. Tích của $\mathbf a_3$ với $\mathbf u_2$ là $-\tfrac12+1=\tfrac12$, tích của $\mathbf u_2$ với chính $\mathbf u_2$ là $\tfrac14+\tfrac14+1=\tfrac32$. Vậy hình chiếu của $\mathbf a_3$ lên $\mathbf u_2$ là $\tfrac13\mathbf u_2$, và

$$\mathbf u_3=\mathbf a_3-\tfrac12\,\mathbf a_1-\tfrac13\,\mathbf u_2=\left(\tfrac23;\ -\tfrac23;\ \tfrac23\right)$$

vuông góc với cả hai. Lần này cái mũ nằm yên.

| Thanh thứ ba bớt đi | Còn lại | Tích với thanh thứ nhất | Tích với thanh thứ hai mới |
|---|---|---:|---:|
| ½ thanh thứ nhất và ½ thanh thứ hai cũ | (½; −1; ½) | −½ | −¼ |
| ½ thanh thứ nhất và ⅓ thanh thứ hai mới | (⅔; −⅔; ⅔) | 0 | 0 |

![Hình 5. Thanh thứ ba bên cạnh thanh thứ nhất. Bớt hình chiếu lên thanh thứ hai cũ thì quá tay, bớt hình chiếu lên thanh mới thì được góc vuông.](figs/05-vi.svg)

Cả phương pháp chỉ có thế, gọi là **quá trình Gram-Schmidt**. Giữ thanh thứ nhất. Với mỗi thanh tiếp theo, bớt đi hình chiếu lên từng thanh đã chỉnh xong. Nếu còn muốn chúng thành thước đo như bên bờ ao, thì cuối cùng chia mỗi thanh cho độ dài của chính thanh ấy, và ta được một bộ khung trực chuẩn.

::: {.verse}
**Bàn thợ của bác William**

| Thanh đầu cứ để đứng yên,
| Thanh hai trừ bóng in trên thanh đầu.
| Đến thanh ba, biết trừ đâu?
| Bóng trên thanh mới, đừng cầu thanh xưa.
| Trừ xong mà chẳng còn thừa,
| Ấy là số học, ai lừa ai đâu!
:::

## Thanh gỗ biến mất

Hai câu cuối nói về thanh thứ tư mà Oliver mang theo phòng khi thiếu, $(1;2;1)$. Tích với thanh thứ nhất là $3$, nên phải bớt $\tfrac32\mathbf a_1$, còn $(-\tfrac12;\tfrac12;1)$. Tích với $\mathbf u_2$ là $-\tfrac12+1+1=\tfrac32$, bằng đúng tích của $\mathbf u_2$ với chính $\mathbf u_2$, nên phải bớt nguyên một lần $\mathbf u_2$, và chẳng còn gì. Cái ê-tô trống trơn. Oliver cúi xuống tìm dưới gầm bàn.

![Hình 6. Mặt phẳng của hai thanh đầu, nhìn thẳng từ trên xuống. Thanh thứ tư nằm trong đó. Bớt xong hai hình chiếu thì còn lại mũi tên có độ dài 0.](figs/06-vi.svg)

Không ai làm sai cả. Thanh thứ tư là tổng của hai thanh đầu, $(1;1;0)+(0;1;1)$, nên nằm ngay trong mặt phẳng của chúng. Một thanh như vậy không có phần nào vuông góc với mặt phẳng ấy. Khi kết quả là $\mathbf 0$, quá trình đã tìm ra một thanh phụ thuộc tuyến tính vào các thanh trước, và ta bỏ thanh ấy ra ngoài. Còn nếu các thanh độc lập tuyến tính thì bước nào cũng còn lại một ít, vì nếu hết sạch thì thanh ấy đã pha được từ các thanh trước rồi.

Nguy hiểm là trường hợp ở giữa. Khi một thanh gần như nằm trong mặt phẳng của các thanh kia, phần còn lại rất ngắn, và một sai số nhỏ lúc tính đã là lớn so với mẩu còn lại ấy. Hãy lấy $(1;0)$ và $(1;\ 0{,}01)$. Phần còn lại phải là $(0;\ 0{,}01)$. Nếu tính lệch đi chỉ $0{,}01$ mà ra $(0{,}01;\ 0{,}01)$ thì thanh mới đã nghiêng mất $45$ độ.

Lúc ấy còn phải để ý xem ta đo trên thanh gỗ nào. Bác William đo mọi hình chiếu trên thanh gỗ lúc mới đưa tới. Cũng có thể đo hình chiếu tiếp theo trên phần còn lại của thanh gỗ. Trên giấy thì hai cách như nhau, vì những phần đã bớt đều vuông góc với thanh mới tiếp theo, không thêm gì vào tích. Trên máy tính thì không như nhau. Để tránh chuyện này ta sẽ cần đến một tấm gương, hai truyện nữa sẽ gặp.

## Tam giác biên lai

Cuối ngày, bác William có đầy một hộp biên lai. Alice xếp biên lai của hai thanh nhỏ trước, vì số của chúng ngắn. Cô bắt đầu bằng việc cắt cả hai thanh mới cho dài đúng $1$. Thanh nào cũng đang dài $\sqrt5$, nên $\mathbf q_1=\tfrac1{\sqrt5}(2;1)$ và $\mathbf q_2=\tfrac1{\sqrt5}(-1;2)$. Thước đã đổi thì biên lai cũng phải viết lại. Biên lai cũ ghi $\mathbf a_2=1\,\mathbf a_1+\mathbf u_2$. Một thanh $\mathbf a_1$ là $\sqrt5\,\mathbf q_1$, còn $\mathbf u_2$ là $\sqrt5\,\mathbf q_2$. Vậy số $1$ trên biên lai thành $\sqrt5$, và thanh cũ thứ hai là $\sqrt5\,\mathbf q_1+\sqrt5\,\mathbf q_2$, còn thanh thứ nhất chỉ là $\sqrt5\,\mathbf q_1$:

$$\underbrace{\begin{pmatrix}2&1\\1&3\end{pmatrix}}_{A}=\underbrace{\frac1{\sqrt5}\begin{pmatrix}2&-1\\1&2\end{pmatrix}}_{Q}\ \underbrace{\begin{pmatrix}\sqrt5&\sqrt5\\0&\sqrt5\end{pmatrix}}_{R}$$

![Hình 7. Thanh cũ, thanh mới và biên lai. Dưới đường chéo chính không có gì, vì không bao giờ phải bớt của thanh trước một phần nào của thanh đến sau.](figs/07-vi.svg)

Dưới đường chéo chính của $R$ là số $0$. Nhất định phải thế, vì thanh thứ nhất xong trước khi thanh thứ hai đến, nên không lẫn gì của thanh thứ hai. Với mười thanh thì sẽ có cả một tam giác toàn số $0$. Cách viết này gọi là **phân tích QR**: $A=QR$, trong đó $Q$ có các cột trực chuẩn, còn $R$ là ma trận tam giác trên, dưới đường chéo chính toàn số $0$.

Vậy hộp biên lai dùng để làm gì? Giả sử phải giải $A\mathbf x=\mathbf b$ với $\mathbf b=(4;7)$. Vì $A=QR$ nên phương trình là $QR\mathbf x=\mathbf b$. Nhân $Q^{\mathsf T}$ vào bên trái cả hai vế. Vế trái thành $Q^{\mathsf T}QR\mathbf x$, mà $Q^{\mathsf T}Q=I$, nên chỉ còn $R\mathbf x=Q^{\mathsf T}\mathbf b$. Vế phải là tích của $\mathbf b$ với hai cây thước, $\tfrac{8+7}{\sqrt5}=3\sqrt5$ và $\tfrac{-4+14}{\sqrt5}=2\sqrt5$. Hàng cuối nói $\sqrt5\,x_2=2\sqrt5$, vậy $x_2=2$. Hàng trên nói $\sqrt5\,x_1+\sqrt5\,x_2=3\sqrt5$, tức là $x_1+x_2=3$, vậy $x_1=1$. Thử lại: một lần $(2;1)$ cộng hai lần $(1;3)$ được đúng $(4;7)$. Hệ tam giác cứ giải từ dưới lên, mỗi hàng chỉ có thêm một ẩn mới.

## Con đường đã đi

![Hình 8. Từ những thanh xiên đến bộ khung vuông góc, và số phận của mớ biên lai.](figs/08-vi.svg)

Hai thanh xà của cái lán giờ đã vuông góc, là $(1;1;0)$ và $(-\tfrac12;\tfrac12;1)$, còn mái lán vẫn nằm nguyên như trước. Oliver đem cách cộng của mình ra thử lại. Hình chiếu của chim sẻ $(2;2;3)$ lên thanh thứ nhất là $(2;2;0)$, lên thanh thứ hai mới là $(-1;1;2)$, cộng lại được $(1;3;2)$. Đúng chỗ mèo ngồi. Lần này cộng là đúng, vì không thanh nào còn dính phần của thanh kia để mà tính hai lần. Ai muốn biết đáp số theo xà cũ thì cứ hỏi tờ biên lai. Mèo ngồi ở $2\,\mathbf a_1+2\,\mathbf u_2$, mà $\mathbf u_2$ là $\mathbf a_2$ bớt nửa $\mathbf a_1$, vậy là $1\,\mathbf a_1+2\,\mathbf a_2$, đúng hai con số mà hệ phương trình ở truyện trước đã cho. Công việc không biến mất. Bác William đã làm rồi, bằng cái cưa, một lần cho mọi con chim sẻ.

Bác William còn thừa ít đồng thau, và hỏi có dùng ma trận $Q$ vào việc gì được không. Các cột của $Q$ vuông góc, cột nào cũng dài $1$, hẳn phải làm ra một cỗ máy tốt. Một cỗ máy có các cột là những cây thước hoàn hảo thì làm được gì?

## Bí mật toán học

> Cho các vector độc lập tuyến tính $\mathbf a_1,\dots,\mathbf a_n$. **Quá trình Gram-Schmidt** đặt $\mathbf u_1=\mathbf a_1$, rồi với $k=2,\dots,n$
>
> $$\mathbf u_k=\mathbf a_k-\sum_{i=1}^{k-1}\frac{\langle\mathbf u_i,\mathbf a_k\rangle}{\langle\mathbf u_i,\mathbf u_i\rangle}\,\mathbf u_i,\qquad\mathbf q_k=\frac{\mathbf u_k}{\|\mathbf u_k\|}$$
>
> **Ở mỗi bước**, $k$ vector đầu tiên của bộ mới sinh ra cùng một không gian con như $k$ vector đầu tiên của bộ cũ, và $\mathbf u_k\ne\mathbf 0$.
>
> **Nếu $\mathbf u_k=\mathbf 0$** thì $\mathbf a_k$ pha được từ $\mathbf a_1,\dots,\mathbf a_{k-1}$.
>
> **Phân tích QR:** ma trận $A$ có các cột độc lập tuyến tính viết được thành $A=QR$, trong đó các cột của $Q$ trực chuẩn, còn $R=Q^{\mathsf T}A$ là ma trận tam giác trên với các số dương trên đường chéo chính.

Dấu $\sum$ là một dấu cộng dùng cho cả một loạt số hạng. Mấy chữ ở dưới và ở trên dấu ấy cho biết $i$ chạy qua $1,2,\dots,k-1$, tức là cộng các hình chiếu lên mọi thanh đã chỉnh xong. Công thức thứ nhất đọc là "thanh gỗ bớt đi các hình chiếu", công thức thứ hai cắt thanh ấy cho dài đúng $1$.

## Sổ tay của Alice

| Ý chính | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Gram-Schmidt | Thanh thứ hai bớt đi hình chiếu lên thanh thứ nhất | Làm khung vuông góc từ khung bất kỳ |
| Cùng một không gian con | Mái lán vẫn nằm nguyên như trước | Biết rằng không mất gì |
| Thứ tự | Hai bộ khung cho một mặt phẳng | Nói rõ thanh nào trước |
| Bớt hình chiếu lên thanh mới | Cái mũ nằm yên trên thanh thứ ba | Giữ những góc vuông đã có |
| Còn lại $\mathbf 0$ | Cái ê-tô trống trơn | Tìm ra vector phụ thuộc tuyến tính |
| $A=QR$ | Một tam giác biên lai | Giải hệ phương trình từ dưới lên |

## Thử nghĩ xem

1. Hãy chỉnh cặp $(1;1)$, $(1;7)$. Giữ nguyên thanh thứ nhất.
2. Cặp $(1;2)$, $(3;6)$ thì sẽ ra sao?
3. Lấy bộ số $(1;2;3;4)$ rồi bớt đi hình chiếu lên $(1;1;1;1)$. Còn lại gì, và con số đứng trước $(1;1;1;1)$ liên quan thế nào đến bốn số kia?

::: {.answers}
**Lời giải.** 1. Hai tích là $8$ và $2$, nên thanh thứ hai bớt đi bốn lần $(1;1)$, còn lại $(-3;3)$. Tích với $(1;1)$ bằng $0$. 2. Thanh thứ hai gấp ba thanh thứ nhất, bớt xong không còn gì. 3. Con số ấy là $\tfrac{10}4=2{,}5$, trung bình cộng của bốn số. Còn lại $(-1{,}5;\ -0{,}5;\ 0{,}5;\ 1{,}5)$, tức là độ lệch của mỗi số so với trung bình.
:::

## Ghi chú lịch sử

**Từ một hãng bảo hiểm.** Từ năm 1875, Jørgen Pedersen Gram làm việc cho hãng bảo hiểm Hafnia. Năm 1879 ông nhận bằng tiến sĩ khoa học với một bài về chuỗi và bình phương tối thiểu, chính là đề tài của chương sau. Về sau ông còn mở hãng bảo hiểm riêng. Quá trình này mang tên ông, tuy ông không phải người đầu tiên. Có lẽ người đầu tiên là Laplace, còn Cauchy đã dùng cách này năm 1836. Năm 1916, trên đường tới một cuộc họp của Viện Hàn lâm Đan Mạch, Gram bị một chiếc xe đạp đâm phải và qua đời.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Jorgen Pedersen Gram", MacTutor, Đại học St Andrews.*

**Cái tên thứ hai.** Erhard Schmidt mô tả quá trình này trong một bài báo năm 1907, cho các hàm số chứ không phải cho gỗ. Năm sau ông viết về những dãy gồm vô số con số, và cho chúng một tích trong cùng một độ dài, như Alice đã làm với hai bản nhạc. Trong những không gian như thế không ai đem ê ke sắt ra áp thử được. Chỉ có thể làm theo quá trình ấy, rồi xem các tích có ra $0$ không.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Erhard Schmidt", MacTutor, Đại học St Andrews.*

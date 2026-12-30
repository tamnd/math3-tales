---
title: Ông nhân viên chỉ nhân với một
form: 2
quote: "Có người hỏi tôi có thử lại không. Có chứ, thử hai lần, mà lần nào cũng y như cũ."
by: "Ông nhân viên ở ô cửa thứ hai, chuyên nhân với một"
---

Ông nhân viên ngồi ở ô cửa thứ hai có chỗ làm sướng nhất xưởng, vì việc của ông là nhân mọi thứ với một. Ba mươi năm nay ông chưa tính sai lần nào. Ông ngồi ở ô cửa thứ nhất thì nhân với ba. Ông này gầy, và không có thì giờ đọc báo.

Hai ông được xếp ngồi sau quầy từ đầu tuần, khi cỗ máy xanh bị đem đi sửa. Cỗ máy xanh nhận vào một mũi tên, tức là một cặp số, rồi trả ra một mũi tên khác:

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix},\qquad A\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}2x+y\\x+2y\end{pmatrix}$$

Cỗ máy dùng bốn con số và trộn tất cả vào nhau. Số nào đi ra cũng phụ thuộc cả hai số đi vào. Thế mà bây giờ trên quầy dán một tờ giấy: *Mọi yêu cầu do hai nhân viên giải quyết như thường lệ.*

![Hình 1. Quầy làm việc. Bên trái, mũi tên được cắt làm hai phần. Mỗi ông nhân viên lo một phần, cùng một lúc, rồi bên phải buộc hai phần lại.](figs/01-vi.svg)

Oliver thấy thế là coi thường khách. Hai ông nhân viên không nói với nhau nửa lời, một ông chỉ biết "nhân ba", một ông chỉ biết "nhân một", làm sao thay được cả một cỗ máy trộn lẫn mọi thứ?

## Tách một mũi tên ra

Cỗ máy xanh có hai người bạn lâu năm. Máy đưa $\mathbf v_1=(1;1)$ đến $(3;3)$ và đưa $\mathbf v_2=(1;-1)$ đến $(1;-1)$. Không mũi tên nào bị lệch hướng. Những mũi tên như vậy gọi là vector riêng, còn các số nhân, ở đây là $3$ và $1$, gọi là trị riêng.

Phần lớn mũi tên không được như thế. Oliver đặt lên quầy mũi tên $(3;1)$, một mũi tên hết sức bình thường. Ở bàn đầu, một cô gái cầm con dao nhỏ ngắm mũi tên từ hai phía rồi cắt làm hai phần, một phần dọc theo $\mathbf v_1$, một phần dọc theo $\mathbf v_2$:

$$\begin{pmatrix}3\\1\end{pmatrix}=2\begin{pmatrix}1\\1\end{pmatrix}+1\begin{pmatrix}1\\-1\end{pmatrix}$$

Cô tìm ra số $2$ và số $1$ bằng cách nào? Cô cần $a$ khúc loại thứ nhất và $b$ khúc loại thứ hai. Hàng trên nói $a+b=3$, hàng dưới nói $a-b=1$, vậy $a=2$ và $b=1$. Ông thứ nhất nhận số $2$, thở phì phò, viết ra số $6$. Ông thứ hai nhận số $1$, xem xét đủ mọi mặt, rồi viết ra số $1$. Ở bàn cuối, người ta buộc hai phần lại với nhau:

$$6\begin{pmatrix}1\\1\end{pmatrix}+1\begin{pmatrix}1\\-1\end{pmatrix}=\begin{pmatrix}7\\5\end{pmatrix}$$

Cỗ máy xanh thì cho $2\cdot3+1=7$ và $3+2\cdot1=5$. Vẫn là mũi tên ấy.

![Hình 2. Mũi tên (3; 1) gồm hai bước theo người bạn thứ nhất và một bước theo người bạn thứ hai. Cỗ máy nhân phần thứ nhất với 3 và để yên phần thứ hai.](figs/02-vi.svg)

Không thể khác được, vì ma trận làm gì với một tổng thì cũng làm đúng như thế với từng phần (xem mục 3.1). Vậy ta được phép cắt trước rồi kéo sau, và trên đường thẳng của mình, phần nào cũng chỉ gặp một con số. Cỗ máy trộn những bước về phía đông với những bước về phía bắc. Còn nếu đo mũi tên bằng những bước theo $\mathbf v_1$ và $\mathbf v_2$ thì cỗ máy này chẳng trộn lẫn gì cả.

::: {.verse}
**Ô cửa thứ hai**

| Ông thứ nhất nhân ba,
| Thở phì phò, rã rời.
| Ông thứ hai hát ca,
| Nhân một, rất thảnh thơi.
|
| Nhận mũi tên trên tay,
| Ông đặt vào khay gỗ:
| "Nhân một, vẫn thế này,
| Còn nguyên, nằm đúng chỗ."
|
| "Hai người thôi sao bác?"
| Ông lau bút, trả lời:
| "Việc này cần ai khác?
| Chào cậu. Mai lại chơi."
:::

## Ba chiếc bàn xếp hàng

Việc của cô gái ở bàn đầu và việc của bàn cuối cũng viết được thành ma trận. Xếp hai người bạn thành hai cột của ma trận $P$. Khi ấy $P$ là việc buộc gói, biến "hai khúc loại một, một khúc loại hai" thành mũi tên $(3;1)$. Ma trận nghịch đảo $P^{-1}$ là việc cắt gói ra. Với mũi tên $(x;y)$, cô gái tính được $a=\tfrac12(x+y)$ và $b=\tfrac12(x-y)$, và đó chính là hai hàng của $P^{-1}$:

$$P^{-1}=\begin{pmatrix}\tfrac12&\tfrac12\\\tfrac12&-\tfrac12\end{pmatrix},\qquad P^{-1}\begin{pmatrix}3\\1\end{pmatrix}=\begin{pmatrix}2\\1\end{pmatrix}$$

Ở giữa là hai ông nhân viên. Vì hai ông không bao giờ nói chuyện với nhau, ma trận $D$ của họ chỉ có số trên đường chéo chính, còn lại toàn số $0$:

$$P=\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad D=\begin{pmatrix}3&0\\0&1\end{pmatrix},\qquad A=PDP^{-1}$$

Công thức này đọc từ phải sang trái. Trong $A\mathbf x=PDP^{-1}\mathbf x$, mũi tên đứng ở bên phải, nên ma trận nằm sát mũi tên sẽ làm việc trước. Đầu tiên $P^{-1}$ mở gói, rồi $D$ kéo giãn, cuối cùng $P$ buộc lại.

![Hình 3. Ba chiếc bàn xếp theo thứ tự trong công thức. Mũi tên đi vào từ bên phải và đi ra ở bên trái.](figs/03-vi.svg)

Ma trận nào viết được như thế gọi là ma trận **chéo hóa được**, và việc viết ra như thế gọi là **chéo hóa**. Tên nghe lạ tai, nhưng ý thì ngắn: nhìn theo hướng các vector riêng, ta thấy cỗ máy chỉ biết kéo giãn.

Vì sao công thức đúng? Hãy so $AP$ với $PD$, từng cột một. Các cột của $AP$ là kết quả khi cho các cột của $P$ qua máy (xem mục 3.2), nên $(1;1)$ thành $(3;3)$, còn $(1;-1)$ vẫn thế. Trong $PD$, hai cột của $P$ được nhân với $3$ và $1$, và ta lại được $(3;3)$ và $(1;-1)$. Với vector riêng, hai việc đó luôn cho cùng kết quả, vậy $AP=PD$. Nhân cả hai vế với $P^{-1}$ ở bên phải, ta được $A=PDP^{-1}$.

Hôm sau, hai ông đổi chỗ cho nhau để ngắm cảnh, mà chẳng ai báo cho cô gái cầm dao. Thế là số $2$ bị nhân với $1$, số $1$ bị nhân với $3$, mũi tên $(3;1)$ trở ra thành $(5;-1)$, và khách phàn nàn. Hai ông muốn ngồi thế nào cũng được, nhưng mỗi cột của $P$ phải đứng đúng vị trí của trị riêng tương ứng trong $D$. Còn độ dài của mỗi cột thì tùy ý, miễn là cột khác vector $\mathbf 0$. Nếu dùng $(5;5)$ thay cho $(1;1)$, cô gái sẽ đếm được ít khúc hơn, mà kết quả không đổi.

## Mua mười máy, trả tiền một máy

Hôm sau nữa, một ông khách muốn cho mũi tên của mình qua máy mười lần. Ông nhân viên gầy tái mặt. Nhưng hãy xem điều gì xảy ra khi ba chiếc bàn được xếp lặp đi lặp lại:

$$A^3=PD\,P^{-1}P\,D\,P^{-1}P\,D\,P^{-1}=PD^3P^{-1}$$

Giữa hai vòng, gói hàng vừa được buộc xong đã bị đem về bàn đầu cắt ra ngay. Buộc rồi cắt như thế là công cốc, nên ta bỏ đi. Chỉ còn lần cắt đầu tiên và lần buộc cuối cùng, ở giữa hai ông nhân viên cứ việc nhân liền một mạch.

![Hình 4. Ba vòng liền nhau. Lần buộc nào vừa xong đã bị cắt thì gạch bỏ.](figs/04-vi.svg)

| Số vòng | Ông thứ nhất | Ông thứ hai | Mũi tên sau khi buộc |
|---:|---:|---:|---:|
| 0 | 2 | 1 | (3; 1) |
| 1 | 6 | 1 | (7; 5) |
| 2 | 18 | 1 | (19; 17) |
| 3 | 54 | 1 | (55; 53) |
| 10 | 118 098 | 1 | (118 099; 118 097) |

Với mười vòng, ông thứ nhất chỉ cần tính $2\cdot3^{10}=118\,098$. Nói chung $A^k=PD^kP^{-1}$, mà muốn lũy thừa $D$ thì chỉ việc lũy thừa từng số trên đường chéo chính. Bảng này còn cho thấy mũi tên đang đi về đâu. Phần thứ hai vẫn bé như cũ trong khi phần thứ nhất cứ lớn mãi, nên hướng của mũi tên càng lúc càng gần hướng của $\mathbf v_1$. Còn đầu mũi tên thì không lại gần đường thẳng ấy hơn. Lúc nào hai bên cũng cách nhau đúng một $\mathbf v_2$.

## Khi không đủ bạn

Oliver bèn muốn thay hết máy móc trong xưởng bằng nhân viên. Như thế đỡ ồn. Nhưng bàn đầu chỉ cắt được một mũi tên khi có đủ hướng cho mọi mũi tên. Máy có $n$ hàng làm việc với những mũi tên có $n$ số, nên cần $n$ vector riêng độc lập tuyến tính, nghĩa là không vector nào ghép được từ những vector còn lại. Thiếu một vector thôi là có những mũi tên không cách nào ghép ra. Khi ấy $P$ không phải là ma trận vuông có nghịch đảo, và không có bàn đầu nào cả.

| Cỗ máy | Vector riêng của nó | Dùng nhân viên được không? | Làm ngược được không? |
|---|---|---|---|
| Máy xanh | hai đường thẳng, ứng với 3 và 1 | được | được |
| Máy làm mọi mũi tên dài gấp đôi | mọi mũi tên, ứng với 2 | được | được |
| Bóng giữa trưa $\begin{pmatrix}1&0\\0&0\end{pmatrix}$ | hai đường thẳng, ứng với 1 và 0 | được | không |
| Máy xô nghiêng $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ | một đường thẳng, ứng với 1 | không | được |
| Quay một phần tư vòng $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | không có, nếu chỉ dùng số thực | không | được |

Cỗ máy $n$ hàng mà có $n$ trị riêng khác nhau thì chắc chắn dùng nhân viên được, vì các vector riêng ứng với những trị riêng khác nhau luôn độc lập tuyến tính. Hai vector như thế không thể nằm chung một đường thẳng, vì chẳng đường thẳng nào được kéo theo hai con số khác nhau cùng một lúc. Có nhiều vector hơn thì cứ lập luận như vậy, thêm từng cái một. Nhưng không bắt buộc phải có $n$ trị riêng khác nhau. Cỗ máy gấp đôi mọi thứ chỉ có một trị riêng, thế mà chẳng cần cắt gì hết.

Bảng có thêm hai cột cuối, vì người ta hay lẫn hai chuyện ấy. Muốn làm ngược được, cỗ máy không được có trị riêng $0$. Muốn dùng nhân viên được, cỗ máy phải có đủ vector riêng. Bóng giữa trưa thì dùng nhân viên được mà không làm ngược được. Máy xô nghiêng thì làm ngược được mà không dùng nhân viên được. Vậy biết chuyện này chưa thể suy ra chuyện kia.

## Hai căn phòng và một cánh cửa

Rồi một hôm, lò sưởi ở phòng ngoài tắt, và hai ông tự tìm ra việc cho mình. Phòng ngoài đang $26$ độ, phòng trong rộng đúng bằng phòng ngoài thì $10$ độ. Cánh cửa ở giữa để ngỏ, và cứ mỗi giờ lại có một phần năm không khí hai bên đổi chỗ cho nhau:

$$M=\begin{pmatrix}0{,}8&0{,}2\\0{,}2&0{,}8\end{pmatrix}$$

Hai nhiệt độ cứ kéo lẫn nhau, tưởng như khó mà theo dõi được. Nhưng vector riêng lại chính là hai người bạn cũ. Hai phòng ấm bằng nhau, như $(1;1)$, thì chẳng có gì thay đổi, vậy $\lambda=1$. Số này cao hơn $0$ bao nhiêu mà số kia thấp hơn $0$ bấy nhiêu, như $(1;-1)$, thì cả hai số đều nhỏ đi, chỉ còn bằng $0{,}8-0{,}2=0{,}6$ lần lúc trước. Vậy một ông trông coi nhiệt độ trung bình, $18$ độ, và cứ để yên. Ông kia trông coi khoảng cách đến trung bình, $8$ độ, và mỗi giờ nhân với $0{,}6$:

$$\begin{pmatrix}26\\10\end{pmatrix}=18\begin{pmatrix}1\\1\end{pmatrix}+8\begin{pmatrix}1\\-1\end{pmatrix},\qquad\text{sau }k\text{ giờ: }\ 18\pm8\cdot0{,}6^k$$

![Hình 5. Nhiệt độ hai căn phòng. Trung bình đứng yên, còn khoảng cách đến trung bình mỗi giờ bị nhân với 0,6.](figs/05-vi.svg)

Sau một giờ, hai phòng còn $22{,}8$ và $13{,}2$ độ. Sau năm giờ là $18{,}6$ và $17{,}4$. Người ta chéo hóa chính là để làm việc này. Hai thứ rối vào nhau được gỡ thành một trung bình và một hiệu, hai bên chẳng dính gì đến nhau, và xét riêng từng bên thì đều dễ. Kỹ sư cũng gỡ như vậy với những bộ phận đung đưa của cây cầu, hay với các dòng điện trong một mạng dây.

## Con đường đã đi

![Hình 6. Cách đưa nhân viên vào thay một cỗ máy.](figs/06-vi.svg)

Cuối tuần, cỗ máy xanh trở về, và ông nhân viên gầy được phép ngồi nghỉ. Trên quầy có ai để lại một mảnh giấy:

::: {.verse}
**Nội quy ba chiếc bàn**

| Bàn đầu cắt gói làm đôi,
|     Bàn hai, hai vị chỉ ngồi mà nhân.
| Bàn ba buộc gói ân cần,
|     Nhớ từ bên phải đọc dần sang đây.
| Trăm vòng thì cũng thế này:
|     Một lần cắt, buộc, nhân ngay trăm lần.
| Nếu không đủ bạn góp phần,
|     Bàn đầu đóng cửa, chẳng cần tiếp ai.
:::

Vậy là hai ông nhân viên làm được việc của cỗ máy xanh. Cô bé Alice chỉ còn băn khoăn về máy xô nghiêng. Máy xô nghiêng và máy gấp đôi, mỗi cỗ chỉ có một trị riêng. Vậy mà một cỗ thừa vector riêng, còn cỗ kia thì thiếu. Con số đã không phân biệt được chúng thì cái gì phân biệt được?

## Bí mật toán học

> Ma trận $A$ cỡ $n\times n$ gọi là **chéo hóa được** nếu $A=PDP^{-1}$, với $D$ là ma trận đường chéo và $P$ là ma trận có nghịch đảo.
>
> **Điều kiện:** khi và chỉ khi $A$ có $n$ vector riêng độc lập tuyến tính. Chúng là các cột của $P$, còn các trị riêng tương ứng nằm trên đường chéo chính của $D$ theo cùng thứ tự.
>
> **Đủ nhưng không cần:** nếu $A$ có $n$ trị riêng khác nhau thì $A$ chéo hóa được.
>
> **Lũy thừa:** $A^k=PD^kP^{-1}$. Nếu $\mathbf x=c_1\mathbf v_1+\dots+c_n\mathbf v_n$ thì $A^k\mathbf x=c_1\lambda_1^k\mathbf v_1+\dots+c_n\lambda_n^k\mathbf v_n$.

Hãy đọc $PDP^{-1}$ từ phải sang trái: cắt thành từng phần, kéo giãn từng phần, buộc lại. Ma trận đường chéo có số $0$ ở mọi chỗ ngoài đường chéo chính, nên mỗi số trên đó làm việc một mình.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tách theo vector riêng | Cô gái cầm dao | Đổi một cỗ máy khó thành mấy cỗ máy dễ |
| $D$ | Hai ông nhân viên không nói chuyện | Mỗi phần chỉ cần một phép nhân |
| $A=PDP^{-1}$ | Ba chiếc bàn, đọc từ phải sang | Viết cả công việc trong một dòng |
| Thứ tự các cột | Hai ông đổi chỗ | Để số nào đi với mũi tên nấy |
| $A^k=PD^kP^{-1}$ | Nút vừa buộc đã cắt | Tính lũy thừa một trăm mà khỏi nhân một trăm lần |
| Thiếu vector riêng | Máy xô nghiêng không có bàn đầu | Biết khi nào cách này không dùng được |
| Trung bình và hiệu | Hai căn phòng và một cánh cửa | Gỡ những thứ rối vào nhau |

## Thử nghĩ xem

1. Một cỗ máy làm $(1;0)$ dài gấp đôi và làm $(1;1)$ dài gấp năm. Cỗ máy ấy đưa $(3;1)$ đến đâu?
2. Ông nhân viên thứ hai chỉ nhân với $1$, vậy có ông để làm gì?
3. Một ma trận hai hàng có các trị riêng $0$ và $4$. Ma trận ấy có chéo hóa được không? Có nghịch đảo không?

::: {.answers}
**Lời giải.** 1. Cắt trước đã: $(3;1)=2(1;0)+1(1;1)$. Qua máy, ta được $4(1;0)+5(1;1)=(9;5)$. 2. Phần mũi tên ông giữ thì chớ để mất. Thiếu phần ấy, $(3;1)$ sẽ trở ra thành $(6;6)$ chứ không phải $(7;5)$. 3. Chéo hóa được, vì hai trị riêng khác nhau. Không có nghịch đảo, vì một trong hai trị riêng là $0$.
:::

## Ghi chú lịch sử

**Trước khi có ma trận.** Năm 1826, Augustin Louis Cauchy nghiên cứu những biểu thức bậc hai, chẳng hạn $2x^2+2xy+2y^2$, tức là cỗ máy xanh của ta trong một lốt khác: ma trận có bốn số $2$, $1$, $1$, $2$. Ông tìm những hướng mới để số hạng hỗn hợp $xy$ biến mất, và nhờ đó tìm ra trị riêng, rồi chéo hóa được cái mà ông gọi là "tableau", nghĩa là một bảng số. Ông còn chứng minh rằng bảng số thực nào có hai bên đường chéo chính giống nhau thì luôn làm được như vậy. Theo các tác giả trang MacTutor, ông không nhận ra những ý tưởng ấy tổng quát đến mức nào. Bài khảo cứu về lý thuyết ma trận của Arthur Cayley mãi đến năm 1858 mới ra đời. Vậy là hai ông nhân viên đã ngồi làm việc hơn ba mươi năm trước khi có người mô tả cỗ máy cho đàng hoàng.

*Nguồn: MacTutor, "Matrices and determinants".*

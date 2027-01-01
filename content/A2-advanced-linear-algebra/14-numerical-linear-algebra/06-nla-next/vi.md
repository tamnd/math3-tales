---
title: Thang máy đi lên
form: 2
quote: "Câu nào cũng đúng, cho đến khi thang máy dừng lại."
by: "Giáo sư Abel, sau tờ báo"
---

Hành lý của Oliver có đúng một câu. Nhiều hơn thì túi không chứa nổi, cậu bảo, vì trong đó đã có mấy viên xúc xắc rồi. Trong lúc bác Gilmirk gạt cần sang chữ LÊN, cậu lấy tấm thẻ ra đọc lại cho mọi người nghe một lần nữa: *Cỗ máy không quên gì thì tới được mọi nơi.*

Đó là điều hay nhất cậu tìm được ở Xưởng Tối, những gian hầm sâu dưới thung lũng. Một cỗ máy **quên** nghĩa là có hai cú đẩy khác nhau mà nó đáp y như nhau. Nơi nó **tới được** là tất cả những gì có thể đi ra. Còn máy của Oliver thì nhận $n$ con số và trả lại $n$ con số. Câu trên tấm thẻ có hai nửa: máy *không quên gì*, và máy *tới được mọi nơi*. Với những máy ấy, có nửa này là được luôn nửa kia. Lý do là một phép đếm ở Chương 2. Số phương mà máy quên cộng với số phương đi ra thì bằng $n$. Nếu máy quên $0$ phương thì có $n$ phương đi ra, mà cũng chỉ có ngần ấy phương thôi. Ngược lại, nếu có $n$ phương đi ra thì máy quên $0$ phương.

Bác Gilmirk, người rung chuông cho thang máy, chẳng có gì để cãi. Bác đưa cho họ một hũ canh mang theo, phần lớn là hành, rồi rung chuông. Buồng thang lắc một cái và đi lên. Lúc đi xuống, thùng hàng xếp kín vách sau. Giờ không còn thùng nào, và mọi người thấy phía ấy của giếng cũng có cửa. Cạnh mỗi cánh cửa có một cái tên, kèm một chữ cái và một con số.

![Hình 1. Giếng thang máy nhìn từ bên cạnh. Ba cánh cửa trong truyện này được ghi bằng một chữ cái và một con số.](figs/01-vi.svg)

Sau những cánh cửa ấy tấm thẻ còn dùng được không? Alice muốn xem nó làm việc trước đã. Cô lấy chiếc đồng hồ năm giờ ở Chương 1, trên đó $4$ cộng $3$ bằng $2$, rồi nhân đôi từng giờ.

| Giờ | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Nhân đôi | 0 | 2 | 4 | 1 | 3 |

Năm giờ đi ra đều khác nhau, vậy không quên gì. Và cả năm giờ đều có mặt. Tấm thẻ nói đúng. Trên đồng hồ này, đến cả số $1$ cũng có một nửa, là số $3$. Rồi thang máy dừng.

## Không bán nửa mũi tên

Trên cửa đề *Xưởng Mũi Tên Không Phép Chia*, bên dưới ghi A6. Trong này bán mũi tên, mà chỉ bán theo số nguyên. Không ai được cắt đôi một mũi tên.

Oliver thử lại phép nhân đôi. Ở đây $0,1,2,3$ thành $0,2,4,6$. Hai số khác nhau vẫn khác nhau, vậy cỗ máy không quên gì. Rồi cậu đợi số $1$. Số $1$ không ra. Mà cũng không thể ra, vì cái nửa sinh ra nó thì ở đây không bán.

![Hình 2. Nhân đôi trên đồng hồ năm giờ, và nhân đôi với số nguyên. Trên đồng hồ giờ nào cũng có mũi tên tới, bên dưới thì cứ hai số lại sót một.](figs/02-vi.svg)

Với hai mặt số cũng chẳng khá hơn. Alice lấy tấm biển đưa $(a;b)$ thành $(2a+b;\,a+2b)$. Cộng hai mặt số đi ra thì được $3a+3b$, vậy tổng của chúng luôn chia hết cho $3$. Cặp $(1;0)$ có tổng bằng $1$, nên không bao giờ ra. Một tấm biển khác đưa $(a;b)$ thành $(2a+b;\,a+b)$, và tấm này tới được mọi cặp: $(x;y)$ đến từ $(x-y;\,2y-x)$.

| Tấm biển | Định thức | Quên | Tới được |
|---|---:|---|---|
| $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ | 3 | không gì cả | một phần ba số cặp |
| $\begin{pmatrix}2&1\\1&1\end{pmatrix}$ | 1 | không gì cả | mọi cặp |
| $\begin{pmatrix}2&1\\4&2\end{pmatrix}$ | 0 | $(1;-2)$ | chỉ các cặp $(x;2x)$ |

![Hình 3. Những nơi tấm biển thứ nhất tới được: cứ ba cặp số nguyên thì có một. Cả hai phương đều có mặt, thế mà phần lớn các cặp vẫn vắng.](figs/03-vi.svg)

Cột thứ hai cho biết chỗ vướng nằm ở đâu. Muốn cho một tấm biển chạy lùi, ta nhân và trừ các số nguyên, rồi cuối cùng chia cho định thức. Sau cánh cửa này chỉ được chia cho $1$ và $-1$. Vậy mỗi nửa câu của Oliver giờ có điều kiện riêng. Máy không quên gì nếu định thức khác $0$. Máy tới được mọi nơi nếu định thức bằng $1$ hoặc $-1$.

Còn phép đếm thì sao? Nó vẫn đúng, nhưng nó đếm số phương. Máy nhân đôi có một phương, và $2,4,6$ nằm trên phương ấy, nên theo phép đếm thì chẳng thiếu gì. Ở nơi được phép chia, có một mũi tên là có mọi mũi tên cùng phương, vì ta kéo nó dài ra bao nhiêu lần cũng được. Ở đây chỉ được kéo một số nguyên lần. Từ số $2$ ta có $4$ và $6$, còn $1$ và $3$ tuy cùng phương nhưng bị bỏ sót.

## Không có nhịp

Đến cửa sau, chưa kịp đọc tên đã nghe tiếng máy chạy: *Cối Xay Tự Chạy*, N4. Máy này không có nút bấm. Ở dưới kia, máy chạy một nhịp rồi đứng đợi. Còn máy này chạy suốt. Tấm biển của nó cho biết ngay lúc này mỗi mặt số đang chạy nhanh bao nhiêu.

Trước cối xay có một thùng đựng $1$ lít nước, gắn vòi. Nước càng nhiều thì chảy càng nhanh: trong thùng có $x$ lít thì mỗi phút chảy ra $x$ lít. Vậy cái thùng là một cối xay có một mặt số, và tấm biển của nó chỉ gồm một số $-1$. Ở một xưởng có nhịp, việc này xong ngay. Sau một nhịp dài một phút, còn $1-1=0$ lít. Thùng cạn, và chẳng ai nói được lúc đầu có bao nhiêu nữa. Nếu chia thành hai nhịp nửa phút, mỗi nhịp lấy đi một nửa phần đang có, thì còn $\frac14$ lít.

| Số nhịp trong một phút | 1 | 2 | 4 | 10 | 100 |
|---|---:|---:|---:|---:|---:|
| Số lít còn lại | 0 | 0,250 | 0,316 | 0,349 | 0,366 |

![Hình 4. Cái thùng trong một phút, khi lấy nước theo một nhịp (nét đứt), hai nhịp, bốn nhịp, và khi vòi chảy không theo nhịp nào.](figs/04-vi.svg)

Nhịp càng ngắn thì càng gần $e^{-1}$, khoảng $0{,}368$. Đó là phần còn lại khi vòi chảy suốt. Sau $t$ phút, $x$ lít trở thành $e^{-t}x$. Số này không bao giờ bằng $0$, và chỉ cần nhân với $e^t$ là biết lúc đầu có bao nhiêu. Cái vòi không quên gì.

Tấm biển nào cũng thế chăng? Oliver tìm tấm hay quên nhất mà cậu biết, một cầu thang hai bậc: $A$ đưa $(x;y)$ thành $(y;0)$. Ở dưới kia, sau hai nhịp là nó quên sạch. Còn ở cối xay, nó nói rằng: mặt số thứ nhất chạy với tốc độ $y$, mặt số thứ hai đứng yên. Sau $t$ phút, các mặt số chỉ $(x+ty;\,y)$. Ai muốn quay về thì bớt $ty$ đi. Chẳng mất gì cả.

Người ta viết $e^{tA}$ để chỉ kết quả sau $t$ phút của cối xay mang tấm biển $A$. Đó là chuỗi của số $e$, nhưng đặt tấm biển vào trong: $I+tA+\frac12t^2A^2+\cdots$. Với tấm biển của Oliver, chuỗi dừng sau $tA$ vì $A^2=0$. Cối xay lúc nào cũng chạy lùi được, và $e^{-tA}$ làm việc ấy. Tấm biển nào cũng vậy, điều này ta tạm tin cho đến tập N4. Vậy sau cánh cửa này không bao giờ có gì bị quên, và theo phép đếm thì tới được mọi nơi. Oliver vuốt tấm thẻ cho phẳng lại.

::: {.verse}
**Ba cánh cửa**

| Cửa đầu không bán nửa,
| Nhân đôi, chẳng ra ba.
| Cửa hai, máy chạy mãi,
| Chạy ngược, lại về nhà.
|
| Cửa ba, hàng mặt số
| Đi mãi chẳng tận cùng.
| Thẻ chỉ đúng một nửa,
| Xin cẩn thận khi dùng.
:::

## Không có điểm cuối

Cánh cửa thứ ba ướt ở dưới chân. Trên cửa đề *Đại Dương Hàm Số*, N7, và mỗi con cá trong đó là cả một đường cong. Đường cong có giá trị ở từng chỗ, nên nó là một cú đẩy vào vô số mặt số. Họ không ra xa. Gần bờ có một quãng nông, ở đó các mặt số đứng cạnh nhau thành một hàng. Hàng bắt đầu từ cửa và không bao giờ hết.

Cỗ máy ở đây tả một câu là xong. Mỗi mặt số chuyển con số của mình cho mặt số kế bên phải, còn mặt số đầu tiên chỉ $0$:

$$(x_1;x_2;x_3;\dots)\mapsto(0;x_1;x_2;\dots).$$

Không có gì bị quên, vì mọi con số vẫn đọc được, chỉ lùi sang một chỗ. Vậy mà cú đẩy $(1;0;0;\dots)$ không bao giờ đi ra. Oliver cho máy chạy theo chiều kia, mỗi mặt số chuyển con số của mình sang trái. Giờ thì muốn gì cũng ra được. Nhưng $x_1$ thì mất.

![Hình 5. Hàng mặt số không có điểm cuối. Sang phải thì không quên gì, nhưng mặt số đầu chỉ có thể chỉ 0. Sang trái thì tới được mọi nơi, nhưng con số đầu rơi mất.](figs/05-vi.svg)

Vậy hai nửa của câu chẳng còn dính dáng gì đến nhau. Lần này lý do hỏng ở chỗ nào? Ở đây muốn chia bao nhiêu cũng được. Nhưng phép đếm là: lấy $n$ trừ đi số phương bị quên thì được số phương đi ra. Một hàng vô tận bớt đi một mặt số vẫn là một hàng vô tận, nên từ đó không ai biết được là đang thiếu một. Ở dưới kia, cỗ máy nào giữ nguyên mọi độ dài thì luôn chạy lùi được, vì nó không quên gì. Phép dời sang phải cũng giữ nguyên độ dài, $(3;4;0;0;\dots)$ và $(0;3;4;0;\dots)$ đều dài $5$, thế mà nó vẫn bỏ sót một mặt số.

## Mặt sau tấm thẻ

Trong thang máy im lặng một lúc. Oliver bảo cậu sẽ vứt tấm thẻ đi. Alice lấy nó khỏi tay cậu, lật lại và viết vào mặt sau: *Nếu được phép chia, và nếu hàng mặt số có điểm cuối.*

Đó là hai chỗ mà lý do phải tựa vào. Ở cửa thứ nhất thiếu chỗ tựa thứ nhất, ở cửa thứ ba thiếu chỗ tựa thứ hai. Ở cối xay thì có đủ cả hai. Có đủ hai chỗ tựa thì mặt trước tấm thẻ luôn đúng. Thiếu một chỗ thì nó có thể sai, và ta phải xem lại.

Còn một thứ nữa nên mang theo: hãy chọn trục sao cho cỗ máy trở nên đơn giản. Tấm biển ở cửa thứ nhất, có các hàng $2;1$ và $1;2$, nhân mũi tên $(1;1)$ với $3$ và nhân mũi tên $(1;-1)$ với $1$. Ở cối xay, hai trục ấy là một món quà. Mỗi trục tự chạy riêng, trục này với $e^{3t}$, trục kia với $e^t$. Ở Xưởng Mũi Tên thì chúng chẳng giúp được gì, bởi vì

$$(1;0)=\tfrac12(1;1)+\tfrac12(1;-1),$$

mà ở đó không bán một nửa.

![Hình 6. Hai trục (1; 1) và (1; −1). Với số nguyên, chúng chỉ tới được các chấm đặc. Cặp (1; 0) thì phải cần đến một nửa.](figs/06-vi.svg)

Thang máy đi qua những cửa còn lại mà không dừng. Alice ghi lại bốn cửa.

| Cửa | Tập sách | Ở đó có chuyện gì |
|---|---|---|
| N12 | Lý thuyết phổ | Những cỗ máy vô tận, có máy không có vector riêng nào |
| G3 | Đường cong và mặt cong | Các dạng ở Chương 10 đo một ngọn đồi |
| P2 | Thống kê | Cái bóng của dữ liệu |
| C3 | Đại số tuyến tính số | Cỗ máy ít chữ số, lần này có kèm chứng minh |

Rồi cánh cửa lưới mở ra. Trên này sáng đến mức nhìn được xa hơn ba bước rất nhiều, nên trong giây lát chẳng ai biết phải nhìn vào đâu. Giáo sư Abel mua một tờ báo mới. Oliver cất tấm thẻ vào túi, mặt sau quay ra ngoài.

Tít dưới sâu, có ai đó gõ vào một cỗ máy, một tiếng, rồi đợi.

## Con đường đã đi

![Hình 7. Đường đi của truyện. Ba cánh cửa, và điều khác đi sau mỗi cửa.](figs/07-vi.svg)

Một câu đã theo thang máy đi lên. Ở nơi không được chia thì câu ấy có thể sai, và với số nguyên, mỗi nửa câu có điều kiện riêng. Ở nơi máy chạy không theo nhịp thì nó đúng, vì ở đó không bao giờ có gì bị quên. Ở nơi hàng mặt số không có điểm cuối thì nửa nào cũng có thể đúng một mình. Cứ hỏi lý do của câu ấy dựa vào đâu, ta sẽ đoán trước được những điều này: nó cần phép chia, và cần một mặt số cuối cùng.

::: {.verse}
**Mang gì lên trên**

| Để đèn ở lại hầm sâu,
| Để bầu hơi nước, để cầu thang xoay.
| Tiếng vang, tiếng gõ nơi này,
| Đồng hồ trên vách ngày ngày trông coi.
|
| Mang lên một tấm thẻ thôi,
| Câu ghi mặt trước thuộc lời từ lâu.
| Còn dòng chữ nhỏ mặt sau
| Ghi câu ấy đứng nhờ đâu mới bền.
:::

## Bí mật toán học

> **Số chiều hữu hạn, trên một trường.** Cho $V$ là không gian hữu hạn chiều trên một trường và $T:V\to V$ tuyến tính. Khi đó $T$ không quên gì (chỉ có $0$ đi về $0$) khi và chỉ khi $T$ tới được cả $V$.
>
> **Số nguyên.** Cho $A$ là ma trận cỡ $n\times n$ gồm các số nguyên, dùng trên các bộ $n$ số nguyên. Nó không quên gì khi và chỉ khi $\det A\ne0$. Nó tới được mọi nơi khi và chỉ khi $\det A=1$ hoặc $\det A=-1$.
>
> **Không có nhịp.** Cho $A$ là ma trận cỡ $n\times n$ với các phần tử thực hoặc phức. Nghiệm của $\mathbf x'=A\mathbf x$ bắt đầu từ $\mathbf x_0$ là $\mathbf x(t)=e^{tA}\mathbf x_0$, trong đó
>
> $$e^{tA}=I+tA+\frac{t^2}{2!}A^2+\frac{t^3}{3!}A^3+\cdots$$
>
> Với mỗi $t$, ma trận này có nghịch đảo là $e^{-tA}$.
>
> **Không có điểm cuối.** Trên không gian của mọi dãy số vô tận, phép dời sang phải không quên gì và không tới được mọi nơi. Phép dời sang trái tới được mọi nơi nhưng có quên.

Ký hiệu $T:V\to V$ nghĩa là $T$ nhận mũi tên của $V$ và trả lại mũi tên của $V$. Ở khẳng định thứ hai có một chiều dễ thấy. Nếu $A$ tới được mọi nơi thì nó tới được các cột của $I$, nên có ma trận nguyên $B$ sao cho $AB=I$. Khi đó $\det A\cdot\det B=1$, mà hai số nguyên có tích bằng $1$ thì cùng là $1$ hoặc cùng là $-1$. Dấu phẩy trên trong $\mathbf x'$ chỉ tốc độ của từng mặt số.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hai điều kiện đứng sau một câu | Mặt sau tấm thẻ | Biết khi nào được dùng |
| $\det A=\pm1$ | Một phần ba số cặp, hay mọi cặp | Cho tấm biển chạy lùi mà không cần phân số |
| $e^{tA}$ | Cái thùng có vòi | Tả những gì thay đổi không ngừng |
| Phép dời | Hàng mặt số không có điểm cuối | Thử trước tiên mọi điều nói về không gian vô hạn chiều |
| Một cơ sở tốt | Hai trục $(1;1)$ và $(1;-1)$ | Làm cỗ máy đơn giản đi, nếu cánh cửa cho phép |

Học điều gì mới, gặp câu nào ta cũng hỏi được như thế: lý do của nó cần những gì, và ở đây có đủ không?

## Thử nghĩ xem

1. Trên đồng hồ sáu giờ, không phải lúc nào cũng chia được. Hãy nhân đôi từng giờ, rồi nhân từng giờ với $5$. Giờ nào bị quên, giờ nào tới được? Trên đồng hồ này tấm thẻ có đúng không?
2. Trong Xưởng Mũi Tên treo hai tấm biển $\begin{pmatrix}3&1\\2&1\end{pmatrix}$ và $\begin{pmatrix}3&1\\1&1\end{pmatrix}$. Tấm nào tới được $(1;0)$?
3. Xét mọi đa thức của $x$. Một máy nhân với $x$, máy kia lấy đạo hàm. Mỗi máy quên gì và bỏ sót gì?

::: {.answers}
**Lời giải.** 1. Nhân đôi thì được $0,2,4,0,2,4$. Máy quên số $3$ và bỏ sót các giờ lẻ. Nhân với $5$ thì được $0,5,4,3,2,1$, vậy không quên gì và tới được tất cả. Ở đây tấm thẻ đúng, nhưng vì lý do khác: sáu giờ cho sáu kết quả khác nhau thì chúng lấp kín cả sáu chỗ. 2. Tấm thứ nhất có định thức $1$ và tới được, bằng $(1;-2)$. Tấm thứ hai có định thức $2$. Từ $3a+b=1$ và $a+b=0$ suy ra $a=\frac12$, nên nó bỏ sót $(1;0)$. 3. Máy nhân với $x$ không quên gì và bỏ sót mọi đa thức có số hạng tự do, chẳng hạn $1$. Máy đạo hàm quên các hằng số và tới được mọi nơi. Không gian của mọi đa thức không có cơ sở hữu hạn, nên ở đây tấm thẻ không hứa gì.
:::

## Ghi chú lịch sử

**Một người phụ nữ hỏi: lý do ấy phải dựa vào đâu?** Năm 1921, Emmy Noether công bố một bài về lý thuyết iđêan trong các vành. Vành là một tập gồm các số, hay những thứ giống như số, trong đó cộng, trừ, nhân được, còn phép chia thì không hứa. Một định lý trong bài cắt một iđêan, tức là một phần nào đó của vành, thành những iđêan đơn giản hơn. Trước đó Emanuel Lasker, nhà vô địch cờ vua thế giới, đã chứng minh điều này cho các đa thức. Bà chứng minh cho mọi vành giao hoán mà trong đó mỗi chuỗi iđêan lớn dần đều phải dừng. Cho đến năm 1919, bà không có chức vụ gì ở Göttingen. Một khóa giảng của bà vào mùa đông năm 1916 được thông báo dưới tên Hilbert, "có Tiến sĩ E Noether phụ giúp".

*Nguồn: J. J. O'Connor và E. F. Robertson, Emmy Amalie Noether, MacTutor History of Mathematics, University of St Andrews.*

**Vô số mặt số.** Khoảng năm 1909, David Hilbert nghiên cứu các phương trình tích phân. Irving Kaplansky viết rằng công trình ấy dẫn thẳng đến giải tích hàm, ngành nghiên cứu cùng lúc cả một tập hợp các hàm số. Không gian vô tận sau cánh cửa thứ ba, nếu chỉ giữ những dãy có độ dài, mang tên Hilbert.

*Nguồn: J. J. O'Connor và E. F. Robertson, David Hilbert, MacTutor History of Mathematics, University of St Andrews.*

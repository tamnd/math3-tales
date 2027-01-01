---
title: Những cạnh còn thiếu
form: 2
quote: "Bên trong có: mọi thứ, trừ một con thỏ, một cây đàn piano và chiếc găng tay còn lại của tôi."
by: "Một cái nhãn do chính tay bác gác kho viết"
---

Hôm thứ Bảy, cái nhãn ngắn nhất phòng chỉ ghi một số $3$. Nó treo trên một tấm nằm phẳng trên sàn, dựng trên $e_1$ và $e_2$. Thứ tấm ấy không có là cạnh $3$, nên bác gác kho ghi đúng như thế. Theo bác, xưa nay chưa ai tả một tấm ngắn gọn hơn.

Cũng theo cách đó, tấm $13$ được ghi số $2$, tấm $23$ được ghi số $1$. Tiếp theo là kiện không có cạnh nào, chỉ có mỗi cái góc. Nó thiếu cả ba cạnh, nên bác phải ghi cả ba, và rốt cuộc bác đành dùng đến cái nhãn khổ lớn cuối cùng.

Rồi đến lượt tấm xiên hôm thứ Ba, tấm mang nhãn $1,3,6$. Nó pha trộn cả ba loại, nên thứ nó thiếu cũng là một pha trộn: một lần cạnh $3$, ba lần cạnh $2$ và sáu lần cạnh $1$. Oliver dựng cho nó một thanh có hai đầu ở $(0,0,0)$ và $(6,3,1)$. Cậu cứ tưởng thanh ấy sẽ đứng thẳng trên tấm như cột buồm. Nhưng nó ngả hẳn về một bên, và Euclid, vừa định nằm vào bóng râm của nó, liền đứng dậy bỏ đi.

Thanh nào mới đúng là của một tấm xiên, và nó cho biết điều gì về tấm?

![Hình 1. Ba tấm và thứ mà mỗi tấm còn thiếu. Kiện không có cạnh, chỉ có mỗi cái góc, thì thiếu cả ba.](figs/01-vi.svg)

## Cái còn thiếu cũng có dấu

Nhãn ghi các cạnh còn thiếu cũng phải trả lời câu hỏi hôm thứ Năm: xếp theo thứ tự nào? Tấm ghép với cạnh còn thiếu của nó thì thành chiếc hộp đầy đủ $e_{123}$. Ta quy ước: ghép lại phải ra dấu cộng. Tấm $12$ rồi đến cạnh $3$ là $123$, mọi thứ đâu vào đấy. Trong dãy $2,3,1$ các sợi chỉ cắt nhau ở hai chỗ, và dấu vẫn là cộng. Nhưng trong dãy $1,3,2$ có một chỗ cắt, và tích là $-e_{123}$. Vậy với tấm $13$ thì cạnh $2$ phải mang dấu trừ.

| Tấm | Dãy khi thêm cạnh còn thiếu | Số chỗ cắt | Phần còn thiếu |
|---|---|---:|---:|
| $e_{12}$ | $1,2,3$ | 0 | $e_3$ |
| $e_{13}$ | $1,3,2$ | 1 | $-e_2$ |
| $e_{23}$ | $2,3,1$ | 2 | $e_1$ |

Phần còn thiếu của một kiện $\alpha$ được viết là $\star\alpha$ và gọi là **sao Hodge** của nó. Với một pha trộn thì lấy phần còn thiếu của từng mảnh. Vậy với tấm xiên ta có

$$\star(1\,e_{12}+3\,e_{13}+6\,e_{23})=1\,e_3-3\,e_2+6\,e_1=(6,-3,1).$$

Oliver đã quên dấu trừ. Cậu dời đầu thanh từ $(6,3,1)$ sang $(6,-3,1)$, và bây giờ thì nó đứng thẳng trên tấm.

Muốn biết có "đứng thẳng" hay không thì phải có thước, mà cả tuần nay chẳng ai cần đến thước. Ba cạnh của ta trông thế nào cũng được. Với sao Hodge thì như thế chưa đủ. Thứ mà tấm $12$ còn thiếu là cạnh thứ ba, và nếu có người chọn cạnh thứ ba nằm xiên thì tấm ấy thiếu một thanh xiên. Vậy từ đây trở đi, $e_1,e_2,e_3$ dài bằng $1$ và đôi một vuông góc. Khi đó hai mũi tên vuông góc nếu tích vô hướng của chúng bằng $0$, và thanh qua được phép thử với cả hai cạnh của tấm:

$$6\cdot1-3\cdot2+1\cdot0=0,\qquad 6\cdot0-3\cdot1+1\cdot3=0.$$

Điều này có lý do. Hôm thứ Năm, cạnh $w=(x,y,z)$ ghép với tấm này cho $(6x-3y+z)\,e_{123}$. Con số đứng trước chính là tích vô hướng của $w$ với thanh. Các cạnh của tấm nằm trong mặt phẳng của chính nó, ở đó tích bằng $0$, nên thanh vuông góc với chúng. Ở tập một ta đã gặp thanh này, hồi ấy nó tên là **tích có hướng** $u\times v$.

![Hình 2. Tấm xiên với thanh đầu tiên của Oliver và với thanh đúng. Hai thanh chỉ khác nhau một dấu trừ.](figs/02-vi.svg)

## Tấm rộng bao nhiêu?

Nếu độ dài $1$ là một mét thì còn có thể hỏi tấm xiên rộng bao nhiêu mét vuông. Alice lấy đáy và chiều cao. Cạnh $u=(1,2,0)$ có bình phương độ dài $1+4=5$, cạnh $v=(0,1,3)$ có $1+9=10$, và tích vô hướng $u\cdot v=2$. Một phần của $v$ chạy dọc theo $u$, và theo Pythagoras, chỉ phần còn lại mới là chiều cao. Bình phương của nó là $10-\frac{2^2}{5}$. Đáy nhân chiều cao, rồi bình phương, thì được

$$5\cdot\Bigl(10-\frac{2^2}{5}\Bigr)=5\cdot10-2^2=46.$$

![Hình 3. Tấm ấy đặt phẳng trên bàn. Chiều cao là phần còn lại của v sau khi bỏ đi phần chạy dọc theo u.](figs/03-vi.svg)

Diện tích là $\sqrt{46}$, kém $6{,}8$ một chút. Bản thân con số $46$ cũng là một định thức, của một bảng chỉ biết độ dài và góc. Nó được gọi là **định thức Gram**:

$$\det\begin{pmatrix}u\cdot u&u\cdot v\\v\cdot u&v\cdot v\end{pmatrix}=\det\begin{pmatrix}5&2\\2&10\end{pmatrix}=46.$$

Trong lúc đó Oliver chẳng tính toán gì cả. Cậu chỉ đem bình phương cái nhãn. Ba cái bóng của tấm có diện tích $1$, $3$ và $6$, mà $1+9+36=46$. "Pythagoras đấy," cậu bảo, "nhưng dùng cho thảm." Alice đòi một lý do, và lý do ấy đúng với mọi tấm.

Hãy viết $(u\cdot u)(v\cdot v)-(u\cdot v)^2$ ra theo tọa độ. Mỗi tích vô hướng là một tổng lấy trên các chỗ $1,2,3$, nên trong mỗi số hạng của kết quả có hai chỗ gặp nhau. Nếu cả hai là cùng một chỗ $i$ thì được $u_i^2v_i^2-u_i^2v_i^2=0$. Hai chỗ khác nhau $i,j$ thì cho

$$u_i^2v_j^2+u_j^2v_i^2-2\,u_iv_i\,u_jv_j=(u_iv_j-u_jv_i)^2,$$

và trong ngoặc chính là quy tắc ghi ở bìa sổ của bác gác kho. Vậy bình phương của một diện tích bằng tổng bình phương diện tích các bóng của nó. Có nhiều hơn ba chỗ thì vẫn tính y như vậy. Với một cạnh đơn lẻ, đó là định lý Pythagoras quen thuộc. Với hộp thì quy tắc cũng đúng, chỉ cần dùng những định thức cỡ lớn hơn, nhưng ở đây ta tạm công nhận điều đó.

Thanh $(6,-3,1)$ cũng có ba con số ấy, chỉ khác thứ tự và khác một dấu. Độ dài của nó vì thế cũng là $\sqrt{46}$. Vậy thanh cho biết hai điều: tấm nghiêng thế nào và rộng bao nhiêu.

![Hình 4. Bình phương của ba cái bóng, 1, 9 và 36. Gộp lại thành 46 của tấm.](figs/04-vi.svg)

::: {.verse}
**Ba cái bóng**

| Bóng dưới sàn là một,
| Bóng tường này là ba,
| Bóng tường kia là sáu,
| Bình phương rồi cộng ra.
|
| Một, chín, ba mươi sáu,
| Bốn mươi sáu, xong rồi.
| Đo tấm, bình phương lại,
| Vẫn số ấy mà thôi.
:::

## Mặt nào là mặt trên

Nếu gọi tên hai cạnh của tấm theo thứ tự ngược lại thì nhãn thành $-1,-3,-6$ và thanh chĩa xuống dưới. Diện tích vẫn thế. Vậy mặt nào là "mặt trên"? Bản thân cái tấm không biết. Chính ta đã quyết định, khi nói rằng $e_{123}$ được mang dấu cộng chứ không phải $e_{213}$.

Một quyết định như thế gọi là một **định hướng**. Có hai cách định hướng. Mỗi hộp đầy đủ là một số nhân với $e_{123}$, và nếu số ấy không phải là $0$ thì nó lớn hơn $0$ hoặc nhỏ hơn $0$. Ai chọn nửa kia làm nửa dương thì thanh nào cũng quay ngược lại. Vậy để có sao Hodge, cần đến hai thứ mà tích ngoài không hề cần: một cây thước biết đo góc vuông, và một chiếc hộp đầy đủ được coi là dương.

## Nơi một thanh là không đủ

Đến trưa thì Alice đã có một quy tắc để viết lên tường: *mỗi tấm có một thanh vuông góc với nó.* Đúng lúc ấy, chiếc hộp bốn cạnh từ chỗ Số Tám quay về, kèm lời nhờ viết cho cái nhãn mới. Tấm $12$ còn thiếu gì, nếu hộp đầy đủ là $1234$?

Bác gác kho ghi $34$, mà đó là một tấm.

![Hình 5. Bốn cạnh là bốn chấm. Cặp này thiếu đúng cặp kia.](figs/05-vi.svg)

Còn lại đến hai cạnh, một thanh không thay nổi, mà cả hai đều vuông góc với $e_1$ và $e_2$. Vậy trong không gian bốn chiều, các hướng vuông góc với một tấm làm thành cả một mặt phẳng, và trong đó không thanh nào hơn thanh nào. Quy tắc của Alice chỉ đúng trong không gian ba chiều. Có $n$ cạnh thì một tấm thiếu $n-2$ cạnh, và số ấy chỉ bằng một khi $n=3$.

| Số cạnh của hộp đầy đủ | Thứ mà $e_{12}$ còn thiếu |
|---:|---|
| 2 | không thiếu gì, tức là số $1$ |
| 3 | thanh $e_3$ |
| 4 | tấm $e_{34}$ |
| 5 | hộp $e_{345}$ |

Dấu thì vẫn tính như trước. Trong dãy $1,3,2,4$ có một chỗ cắt, nên $\star e_{13}=-e_{24}$. Còn cái nhãn không có tấm hôm qua, $e_{12}+e_{34}$, thì thiếu $e_{34}+e_{12}$, tức là lại đúng cái nhãn ấy.

Nếu lại ghi ra thứ còn thiếu của phần còn thiếu thì phải được kiện ban đầu chứ? Gần đúng như vậy. Hai phần ấy lúc đầu đứng theo thứ tự này, lúc sau đứng theo thứ tự kia, mà với $k$ và $n-k$ cạnh thì có $k(n-k)$ chỗ cắt. Trong không gian ba chiều, số ấy là $0$ hoặc $2$, nên mọi thứ trở về như cũ. Trong không gian bốn chiều, một cạnh đơn lẻ có $1\cdot3=3$ chỗ cắt, nên khi trở về nó mang dấu trừ.

## Con đường đã đi

![Hình 6. Từ cái nhãn ghi số 3 đến sao Hodge.](figs/06-vi.svg)

Bác gác kho thích cách ghi mới đến nỗi dùng luôn cho bữa trưa của mình. Trên hộp cơm bác viết *Không có phô mai, không có giăm bông, không có trứng*. Oliver đang đói, và cậu phải nghĩ rất lâu mới hiểu ra là chẳng có gì để trông mong.

::: {.verse}
**Thứ không có trong hộp**

| Nhãn rằng: không có cạnh ba,
| Một, hai còn đó, đoán ra dễ dàng.
| Nếu như bốn cạnh đủ hàng,
| Thì thêm cạnh bốn đàng hoàng ở trong.
| Ghi riêng chỗ thiếu chưa xong,
| Phải ghi hộp đủ mới hòng đoán ra.
:::

Chủ nhật thì không ai kiểm kê. Nhưng Chủ nhật có bánh mì tròn, và bánh đựng trong túi giấy. Trong túi không có chiếc thứ nhất hay thứ hai, và có hai chiếc cùng loại thì càng vui. Nếu thứ tự chẳng nghĩa lý gì nữa, thì cả tuần cộng với trừ vừa rồi còn lại được gì?

## Bí mật toán học

> **Tích vô hướng của các kiện:** trong một không gian thực có tích vô hướng, $\langle u_1\wedge\cdots\wedge u_k,\;v_1\wedge\cdots\wedge v_k\rangle$ là định thức của các số $\langle u_i,v_j\rangle$. Với một cơ sở trực chuẩn, các kiện $e_S$ có độ dài $1$ và đôi một vuông góc.
>
> **Thể tích:** bình phương thể tích $k$ chiều của hộp dựng trên $v_1,\ldots,v_k$ là định thức Gram $\det\,(\langle v_i,v_j\rangle)$. Nó cũng bằng tổng bình phương của mọi định thức cấp $k$ lấy từ bảng tọa độ.
>
> **Định hướng:** chọn một trong hai nửa của đường thẳng $\Lambda^nV$ sau khi bỏ điểm $0$. Khi đó $\mathrm{vol}=e_1\wedge\cdots\wedge e_n$ là như nhau với mọi cơ sở trực chuẩn thuộc nửa đã chọn.
>
> **Sao Hodge:** ánh xạ tuyến tính $\star$ từ $\Lambda^kV$ đến $\Lambda^{n-k}V$ thỏa mãn $\alpha\wedge\star\beta=\langle\alpha,\beta\rangle\,\mathrm{vol}$. Với $\beta=e_S$ thì đó là quy tắc về các cạnh còn thiếu: trong mọi loại có mặt ở $\alpha$, chỉ $S$ ghép với chúng mới thành hộp đầy đủ. Sao Hodge giữ nguyên độ dài, và $\star\star\alpha=(-1)^{k(n-k)}\alpha$.
>
> **Tích có hướng:** khi số chiều bằng $3$ thì $\star(u\wedge v)=u\times v$. Độ dài của nó là diện tích của tấm.

Tất cả những điều này cần đến số thực và một tích vô hướng. Sao Hodge còn cần thêm định hướng, và nếu chọn định hướng kia thì nó đổi dấu.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\star\alpha$ | Cái nhãn ghi những cạnh còn thiếu | Viết một kiện to thành một kiện nhỏ |
| Định thức Gram | Bảng ghi độ dài và góc | Tính diện tích không cần tọa độ |
| Bình phương các bóng | $1+9+36=46$ | Tính diện tích từ nhãn |
| Định hướng | Hộp đầy đủ nào được coi là dương | Quyết định phía nào là trên |
| Tích có hướng | Thanh đứng thẳng trên tấm | Biết độ nghiêng và diện tích, chỉ trong ba chiều |

## Thử nghĩ xem

1. Hãy tính diện tích của tấm dựng trên $(1,1,1)$ và $(1,0,-1)$ theo hai cách, bằng định thức Gram và bằng nhãn.
2. Trong không gian bốn chiều, $\star e_1$ và $\star e_{24}$ là gì?
3. Alice nói: nếu tăng gấp đôi cả hai cạnh của một tấm thì thanh của nó cũng dài gấp đôi. Cô nói có đúng không?

::: {.answers}
**Lời giải.** 1. Bình phương độ dài là $3$ và $2$, tích vô hướng là $1+0-1=0$, vậy định thức Gram bằng $6$. Nhãn là $-1,-2,-1$, và $1+4+1=6$. Diện tích là $\sqrt6$. 2. $\star e_1=e_{234}$. Trong dãy $2,4,1,3$ các sợi chỉ cắt nhau ở ba chỗ, nên $\star e_{24}=-e_{13}$. 3. Không, dài gấp bốn lần. Độ dài của thanh bằng diện tích của tấm, mà mỗi cạnh tăng gấp đôi thì diện tích lại nhân với $2$.
:::

## Ghi chú lịch sử

**Trung lập có vũ trang.** Năm 1930, William Hodge công bố một bài báo về tích phân trên các mặt và những không gian nhiều chiều hơn. Solomon Lefschetz, người có phương pháp mà Hodge đã dùng, khẳng định công khai rằng bài ấy sai, và viết thư đòi ông rút lại. Tháng Năm năm 1931, hai người gặp nhau trong phòng của Max Newman ở Cambridge. Sau một cuộc tranh luận dài, tình hình là "trung lập có vũ trang", còn Hodge thì được mời sang Princeton. Ở đó ông mất trọn một tháng mới thuyết phục được Lefschetz. Lefschetz liền công khai nhận sai và khen ngợi công trình ấy. Ngôi sao trong câu chuyện này mang tên Hodge.

*Nguồn: J. J. O'Connor và E. F. Robertson, "William Vallance Douglas Hodge", MacTutor.*

**Bên ống bễ.** Élie Cartan là con một người thợ rèn ở làng Dolomieu, vùng núi Alps của Pháp. Ông dùng đại số của Grassmann cho những biểu thức có thể lấy tích phân, gọi là các dạng vi phân, và năm 1899 ông đưa ra định nghĩa chặt chẽ đầu tiên của chúng. Đó là những quy tắc thay phiên, mỗi điểm của không gian có một quy tắc. Khi đã là giáo sư, ông xây một ngôi nhà ở làng cũ. Kỳ nghỉ ông về đó nghiên cứu, và thỉnh thoảng ông sang lò rèn của gia đình, giúp cha và em trai kéo bễ.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Élie Joseph Cartan", MacTutor.*

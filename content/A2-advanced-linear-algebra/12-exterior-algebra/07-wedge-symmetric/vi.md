---
title: Trong túi không có thứ tự
form: 2
quote: "Bánh bỏ vào túi theo thứ tự nào thì phải ăn đúng theo thứ tự ấy."
by: "Bác gác kho, tay cầm chiếc túi giấy rách"
---

Bữa sáng Chủ nhật, hai chiếc bánh mì tròn rơi ra khỏi túi, và bác gác kho muốn biết chiếc nào là chiếc thứ nhất. Ở tiệm bánh, bác đã lấy bút chì đánh số vào mặt dưới từng chiếc. Nhưng rồi Alice lắc túi để nghe xem bên trong có gì, rồi Euclid ngồi lên túi, và bây giờ mặt dưới chiếc nào cũng chỉ còn một vệt chì nhòe, chẳng đọc ra số mấy.

Tiệm bánh bán ba loại: bánh trơn, bánh muối và bánh mè. "Một muối một mè," Oliver bảo, vì cậu ngồi gần nhất. Bác gác kho hỏi hay là một mè một muối. Suốt sáu ngày qua, hỏi thế là động đến dấu cộng, dấu trừ ngay. Còn hôm nay thì cả bàn ngẩng lên nhìn bác, và Alice đưa bơ sang cho bác.

Dù sao hỏi thế cũng đáng trả lời lắm. Có bao nhiêu loại túi đựng hai chiếc bánh, còn thứ tự thì biến đi đâu mất?

![Hình 1. Bữa sáng trong phòng bưu kiện. Hai chiếc bánh, chẳng ai biết chiếc nào là chiếc thứ nhất.](figs/01-vi.svg)

## Chín cặp

Gọi $e_1,e_2,e_3$ là bánh trơn, bánh muối và bánh mè. Nếu lấy ra chiếc thứ nhất rồi đến chiếc thứ hai thì có $3\cdot3=9$ cặp, xếp vừa một bảng vuông. Trong túi thì muối với mè cũng là mè với muối. Vậy hãy gấp bảng theo đường chéo như gấp khăn ăn: mỗi cặp ở phía trên nằm đè lên bạn của nó ở phía dưới. Ba cặp trên đường chéo không có bạn, vì đó là hai chiếc cùng loại. Tổng cộng có $3+3=6$ loại túi.

Với các tấm thì cũng cái bảng ấy lại cho kết quả khác. Ở đó, một cặp và bạn của nó cũng chỉ tính một lần, vì chúng chỉ khác nhau dấu. Nhưng những cặp trên đường chéo có hai cạnh bằng nhau nên bằng $0$. Còn lại $3$ loại tấm.

| | Cặp đổi chỗ | Đường chéo | Số loại |
|---|---|---|---:|
| Túi | vẫn là túi ấy | hai bánh cùng loại càng vui | 6 |
| Tấm | vẫn tấm ấy, thêm dấu trừ | hai cạnh bằng nhau thì cho $0$ | 3 |

Mà $6+3=9$, lại đúng bằng cả cái bảng. Alice thấy chuyện này khéo quá, khó mà là tình cờ. Ăn xong chiếc bánh thứ hai, ta sẽ quay lại với nó.

![Hình 2. Chín cặp. Màu cam và đường chéo là sáu loại túi. Màu xanh lặp lại chúng, còn với các tấm thì lặp lại kèm dấu trừ.](figs/02-vi.svg)

## Nhân mà không kể thứ tự

Với các con số thì xưa nay ta vẫn làm thế. Trong $3\cdot5=5\cdot3$ chẳng ai hỏi số nào đến trước. Vậy hãy viết một cái túi thành một tích, $e_2e_3=e_3e_2$, và hai chiếc bánh trơn là $e_1^2$. Quy tắc vẫn là phải công bằng với từng chỗ, nhờ thế tách được các tổng ra như hồi đi học:

$$(e_1+e_2)^2=e_1^2+2\,e_1e_2+e_2^2.$$

Các pha trộn của mọi loại túi đựng $k$ chiếc bánh làm thành một không gian, gọi là **lũy thừa đối xứng** $S^kV$. Lũy thừa ngoài giúp gì cho các quy tắc thay phiên thì lũy thừa đối xứng giúp đúng như thế cho các quy tắc đối xứng. Một quy tắc là đối xứng nếu đổi hai chỗ cho nhau mà nó không thay đổi. Đây là một quy tắc như thế, có hai chỗ:

$$b(u,v)=u_1v_1+2\,u_1v_2+2\,u_2v_1+3\,u_2v_2.$$

Nó cho mỗi túi đựng bánh trơn và bánh muối một con số. Hai bánh trơn được $b(e_1,e_1)=1$, một trơn một muối được $b(e_1,e_2)=2$ dù theo thứ tự nào, còn hai bánh muối được $b(e_2,e_2)=3$. Một pha trộn thì đọc theo từng loại, nên $(e_1+e_2)^2$ được $1+2\cdot2+3=8$. Cũng như vậy, mọi quy tắc đối xứng có $k$ chỗ đều đọc được các túi đựng $k$ chiếc bánh, và đọc theo lối tuyến tính.

Đây là người quen cũ. Hãy viết $x,y,z$ thay cho $e_1,e_2,e_3$. Khi đó túi đựng hai bánh trơn và một bánh mè là $x^2z$, còn một pha trộn của những túi đựng ba chiếc là một đa thức mà số hạng nào cũng có bậc $3$. Từ ngày biết nhân $x$ với $y$, ta đã nhân trong lũy thừa đối xứng rồi.

## Bánh và vách giấy

Có bao nhiêu loại túi đựng ba chiếc bánh? Người bán bánh có một cách đếm không cần kê ra hết. Ông xếp bánh thành một hàng, bánh trơn trước, rồi bánh muối, rồi bánh mè, và dựng một tờ giấy giữa loại này với loại kế tiếp. Hai bánh trơn và một bánh mè trông thế này: bánh, bánh, giấy, giấy, bánh. Giữa hai tờ giấy chẳng có gì, vì túi ấy không có bánh muối.

Ba chiếc bánh và hai tờ giấy cần $5$ chỗ, và chỉ cần biết ba chỗ nào có bánh là biết cái túi. Chọn ba chỗ trong năm chỗ thì có $10$ cách. Vậy có $10$ loại túi. Với $k$ chiếc bánh và $n$ loại thì cần $n-1$ tờ giấy, và số loại túi là

$$\binom{n+k-1}{k}.$$

![Hình 3. Cả mười loại túi đựng ba chiếc bánh. Hai tờ giấy ngăn bánh trơn, bánh muối và bánh mè.](figs/03-vi.svg)

| Số bánh hoặc số cạnh | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Số loại túi | 1 | 3 | 6 | 10 | 15 | 21 |
| Số loại kiện | 1 | 3 | 3 | 1 | 0 | 0 |

Cái kệ hôm thứ Ba dừng ở chiếc hộp đầy đủ. Các túi thì không bao giờ hết, vì lúc nào cũng bỏ thêm được một chiếc bánh trơn nữa. Bác gác kho là người phải đóng kệ, nên bác mừng vì hôm nay là Chủ nhật.

![Hình 4. Ba loại bánh và ba cạnh. Số loại túi tăng mãi, còn số loại kiện dừng ở chiếc hộp đầy đủ.](figs/04-vi.svg)

::: {.verse}
**Trong túi**

| Bánh mè trước, bánh trơn sau,
| Trơn vào trước cũng như nhau thôi mà.
| Lắc lên một cái, mở ra,
| Chiếc nào vào trước, ai mà biết đâu.
| Kiện mà có cạnh trùng nhau
| Hóa không. Bánh giống, càng mau no lòng.
:::

## Chỉ cần biết đường chéo

Với một quy tắc đối xứng, ta làm được một việc không làm được với các tấm. Hãy đưa cho nó hai lần cùng một vector. Quy tắc thay phiên thì luôn cho $0$. Còn với quy tắc đối xứng $b$, kết quả là một **dạng toàn phương**, $q(v)=b(v,v)$. Với $v=(x,y)$, quy tắc vừa đọc các túi của ta cho

$$q(x,y)=x^2+4xy+3y^2.$$

Đó là những giá trị trên đường chéo, nơi hai chỗ nhận cùng một vector. Từ đó có lấy lại được cả quy tắc $b$ không? Hãy nhìn $q(u+v)$. Theo công thức hồi đi học, trong đó có $q(u)$, $q(v)$ và hai lần $b(u,v)$. Vậy

$$b(u,v)=\tfrac12\bigl(q(u+v)-q(u)-q(v)\bigr).$$

Với $u=(1,0)$ và $v=(0,1)$, ta được $\frac12(8-1-3)=2$, đúng như trước. Quy tắc có hai chỗ thì còn có một cái bảng: số $b(e_i,e_j)$ đứng ở hàng $i$, cột $j$. Bảng của quy tắc này có $1$ và $3$ trên đường chéo, còn số $4$ của $4xy$ thì chia đều, trên $2$ dưới $2$. Muốn thế thì phải chia đôi được. Trên chiếc đồng hồ hai giờ, nơi $1+1=0$, cách này hỏng: ở đó quy tắc $u_1v_2+u_2v_1$ cho $2u_1u_2=0$ mỗi khi $v=u$, giống hệt quy tắc lúc nào cũng bằng $0$.

## Cái bảng làm từ những gì

Ăn xong chiếc thứ hai, cả nhóm quay lại với con số $9$. Oliver có một bảng số không đối xứng, và cậu bảo, vậy thì nó thay phiên. Sách thường gọi loại bảng ấy là phản đối xứng.

$$M=\begin{pmatrix}1&2\\0&3\end{pmatrix}$$

Nhưng bảng thay phiên thì có toàn số $0$ trên đường chéo, và hai số đối nhau qua đường chéo thì ngược dấu. Bảng $M$ chẳng đạt điều nào. Hầu hết các bảng đều không đối xứng mà cũng không thay phiên, nhưng nếu chia đôi được thì bảng nào cũng là tổng của hai bảng như thế. Hãy lấy $M$ và ảnh của nó qua tấm gương là đường chéo. Trung bình cộng của hai bảng thì đối xứng. Phần dư ra thì thay phiên:

$$\begin{pmatrix}1&2\\0&3\end{pmatrix}=\begin{pmatrix}1&1\\1&3\end{pmatrix}+\begin{pmatrix}0&1\\-1&0\end{pmatrix}.$$

Bảng vuông nào cũng làm được thế, và chỉ có đúng một cách. Nếu $M=S+A$, với $S$ đối xứng và $A$ thay phiên, thì ảnh trong gương của $M$ là $S-A$. Vậy $S$ buộc phải là trung bình cộng của hai bảng, còn $A$ là phần dư ra. Vì vậy $6+3=9$ không phải là tình cờ. Với ba loại, mỗi bảng có hai chỗ là tổng của một phần thuộc về các túi, gồm $6$ con số, và một phần thuộc về các tấm, gồm $3$ con số. Viết bằng ký hiệu thì $n^2=\binom{n+1}2+\binom n2$.

![Hình 5. Bảng M là tổng của phần đối xứng và phần thay phiên.](figs/05-vi.svg)

## Khi có ba chỗ

"Thế thì ba chỗ cũng vậy thôi," Alice nói rồi lấy một tờ giấy mới. Có $3\cdot3\cdot3=27$ bộ ba. Có $10$ loại túi và $1$ chiếc hộp đầy đủ. Cô cộng lại, rồi cúi xuống nhìn gầm bàn, như thể có thứ gì vừa rơi xuống đó.

$$27=10+1+16$$

Thiếu mất mười sáu, quá nửa. Với hai thứ thì chỉ có đổi chỗ hoặc để yên. Ba thứ thì đứng được theo $6$ thứ tự, và ngoài bảng đối xứng với bảng thay phiên còn có loại thứ ba, mang **đối xứng hỗn hợp**. Đây là một ví dụ. Mỗi ô của bảng có một địa chỉ gồm ba số. Ở địa chỉ $(1,1,2)$ ta viết giá trị $5$, ở $(1,2,1)$ viết giá trị $-5$, còn mọi ô khác viết giá trị $0$. Muốn có phần đối xứng thì lấy trung bình cộng theo cả sáu thứ tự của địa chỉ. Khi đó $5$ và $-5$ triệt tiêu nhau, nên phần này bằng $0$. Muốn có phần thay phiên thì lấy trung bình có kèm dấu. Nhưng địa chỉ nào ở đây cũng có hai lần số $1$. Đổi chỗ hai số ấy thì địa chỉ vẫn thế mà dấu lại đổi, nên phần này cũng bằng $0$. Còn chính cái bảng thì khác $0$. Nó thuộc về mười sáu ô kia.

![Hình 6. Hai chỗ: túi và tấm lấp đầy cái bảng. Ba chỗ: còn lại mười sáu ô.](figs/06-vi.svg)

Bác gác kho đề nghị ghi lên đó chữ *Linh tinh*. Ai muốn biết thêm thì hãy tìm theo tên *đối xứng hỗn hợp* hoặc *toán tử đối xứng hóa Young*. Còn tuần này, mười sáu ô ấy ta cứ để nguyên chỗ cũ.

## Con đường đã đi

![Hình 7. Từ chiếc túi rách đến mười sáu ô đối xứng hỗn hợp.](figs/07-vi.svg)

Thế là kiểm kê xong. Bác gác kho viết dòng cuối cùng vào sổ: *Bánh: nhận hai chiếc, không thấy chiếc nào.* Rồi bác khóa cuốn sổ vào ngăn tủ cho đến năm sau.

::: {.verse}
**Hết kỳ kiểm kê**

| Sáu ngày ngồi đếm cạnh,
| Cạnh nào cũng có tên.
| Đổi chỗ hai sợi chỉ
| Là dấu trừ hiện lên.
|
| Chủ nhật chẳng đếm cạnh,
| Bánh tròn nằm lẫn nhau.
| Còn mười sáu ô nữa
| Để dành cho năm sau.
:::

Thứ Hai, phòng bưu kiện mở cửa đón khách. Trên bàn có dây, có bìa cứng, có một ngọn đèn, và một tờ giấy ghi: *Xin cứ sờ vào mọi thứ.* Nếu có người đảo ngược cả hàng cạnh, từ cuối lên đầu, thì bạn có nói được ngay là dấu gì, trước cả khi đếm số chỗ cắt không?

## Bí mật toán học

> **Lũy thừa đối xứng:** $S^kV$ có một quy tắc đối xứng $v_1v_2\cdots v_k$, tuyến tính theo từng chỗ, và mỗi quy tắc đối xứng có $k$ chỗ là một ánh xạ tuyến tính trên $S^kV$ theo đúng một cách.
>
> **Số chiều:** các tích của $k$ vector cơ sở, không kể thứ tự và được phép lặp lại, làm thành một cơ sở của $S^kV$. Vậy $\dim S^kV=\binom{n+k-1}{k}$. Số này không bao giờ bằng $0$ khi $n\geq1$.
>
> **Đa thức:** nếu chọn một cơ sở của $V$ và viết một chữ cho mỗi vector trong $n$ vector ấy thì $S^kV$ trở thành không gian các đa thức của những chữ này mà mọi số hạng đều có bậc $k$.
>
> **Dạng toàn phương:** nếu $1+1\neq0$ thì một quy tắc đối xứng $b$ có hai chỗ được xác định bởi $q(v)=b(v,v)$, và $b(u,v)=\frac12(q(u+v)-q(u)-q(v))$.
>
> **Hai chỗ:** nếu $1+1\neq0$ thì mỗi phần tử của $V\otimes V$ viết được theo đúng một cách thành một phần đối xứng cộng một phần thay phiên, và $n^2=\binom{n+1}2+\binom n2$.

Ba điều đầu đúng trên mọi trường. Khi có từ ba chỗ trở lên và $n\geq2$, các phần tử đối xứng và thay phiên không lấp đầy lũy thừa tensor. Phần còn lại mang đối xứng hỗn hợp.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $S^kV$ | Túi giấy đựng $k$ chiếc bánh | Đọc mọi quy tắc đối xứng theo lối tuyến tính |
| $\binom{n+k-1}{k}$ | Bánh xếp hàng, có giấy ngăn | Đếm số loại túi mà không cần kê ra |
| $q$ trả lại $b$ | Chỉ có đường chéo của cái bảng | Đi từ dạng toàn phương về bảng của nó |
| $6+3=9$ | Khăn ăn gấp theo đường chéo | Tách một bảng thành hai phần |
| $27=10+1+16$ | Ngăn kệ ghi chữ *Linh tinh* | Đừng trông chờ điều tương tự với ba chỗ |

## Thử nghĩ xem

1. Một tiệm chỉ có hai loại bánh. Có những loại túi ba chiếc nào? Nếu tiệm có bốn loại thì có bao nhiêu loại túi hai chiếc?
2. Bảng đối xứng nào ứng với $q(x,y)=5x^2-2xy+y^2$?
3. Hãy tách bảng có hai hàng $0,4$ và $2,1$ thành một phần đối xứng và một phần thay phiên.

::: {.answers}
**Lời giải.** 1. Bốn loại: $x^3$, $x^2y$, $xy^2$, $y^3$. Với bốn loại bánh và hai chiếc thì cần ba tờ giấy, và có $\binom52=10$ loại túi. 2. Hai hàng là $5,-1$ và $-1,1$, vì số $-2$ được chia đều cho hai chỗ. 3. Trung bình cộng với ảnh trong gương có hai hàng $0,3$ và $3,1$. Phần dư ra có hai hàng $0,1$ và $-1,0$.
:::

## Ghi chú lịch sử

**Bốn trang gửi Einstein.** Năm 1924, Satyendranath Bose, nhà vật lý ở Dacca, tìm ra một cách mới để suy ra định luật Planck về bức xạ của vật nóng. Bài báo của ông dài bốn trang, và ông gửi nó cho Albert Einstein. Einstein tự tay dịch bài sang tiếng Đức rồi giới thiệu cho một tạp chí. Ngày nay, người ta có thể tả nội dung bài ấy như thế này: các hạt ánh sáng được đếm như bánh trong túi. Không ai hỏi hạt nào là thứ nhất, và bao nhiêu hạt cùng loại cũng được. Về sau Paul Dirac gọi mọi hạt như vậy là *boson*, theo tên của Bose.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Satyendranath Bose", MacTutor.*

**Không có hai cái giống nhau.** Một năm sau, Wolfgang Pauli nêu ra nguyên lý loại trừ: trong một nguyên tử, không có hai electron nào có cùng bốn số lượng tử. Nói theo ngôn ngữ của tuần này, electron là cạnh chứ không phải bánh. Hai electron đổi chỗ thì dấu đổi, và hai electron giống hệt nhau thì cho $0$. Đó là quy tắc hôm thứ Hai của chúng ta, và cách sắp xếp các nguyên tố trong bảng tuần hoàn phụ thuộc vào nó. Năm 1945, Pauli nhận giải Nobel nhờ nguyên lý này.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Wolfgang Ernst Pauli", MacTutor.*

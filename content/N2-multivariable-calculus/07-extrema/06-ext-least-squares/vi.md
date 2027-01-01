---
title: Chín cây cọc trong tuyết
form: 2
quote: "Với ai tôi cũng đồng ý một chút. Thành ra chẳng nhà nào mời tôi ăn tối."
by: "Tấm ván được mời đến phân xử một vụ cãi nhau"
---

Oliver mang theo một cái cưa. Cậu nghĩ có nó thì truyện này sẽ ngắn hơn.

Phía sau Nhà Gỗ Tròn có chín cây cọc, ba hàng mỗi hàng ba cây, cây nọ cách cây kia một mét. Mái che cho con dê sẽ gác lên đó. Bác giữ nhà gỗ đóng cọc từ hồi mùa đông, và khi ấy chẳng cây nào hỏi xem cây bên cạnh lún sâu đến đâu. Bây giờ chúng nhô lên khỏi tuyết, cao thấp tùy ý. Oliver bảo cứ cưa cho cọc nào cũng cao bằng nhau thì ván nào cũng nằm vừa. Bác giữ nhà gỗ gỡ cái cưa khỏi tay cậu. Mỗi cây cọc đánh dấu một thứ vùi dưới tuyết, và bác thà có cái mái xiêu còn hơn phải đi tìm khoai đến tận tháng Sáu.

Cọc đã không chịu thay đổi thì tấm ván phải chịu.

::: {.verse}
**Lời tấm ván**

| Chín cây cọc, chín ý riêng,
| Chiều cây này, lập tức phiền cây kia.
| Thôi đành mỗi chỗ sẻ chia,
| Góc thì cọc nhú, góc lìa một gang.
| Bình phương cộng lại rõ ràng,
| Tổng tôi bé nhất, cả làng hết kêu.
:::

## Chín độ cao

Bác giữ nhà gỗ đo bằng gang tay, từ đầu ngón cái đến đầu ngón út. Ta lấy cây cọc ở giữa làm gốc, đi $x$ mét về phía đông và $y$ mét về phía bắc.

| Độ cao tính bằng gang | $x=-1$, tây | $x=0$ | $x=1$, đông |
|---|---:|---:|---:|
| $y=1$, bắc | 1 | 4 | 7 |
| $y=0$ | 1 | 3 | 5 |
| $y=-1$, nam | 1 | 2 | 3 |

Hàng nào đi từ tây sang đông cũng lên đều, trông rất có hy vọng. Nhưng cứ một mét thì hàng phía bắc lên $3$ gang, hàng giữa lên $2$, hàng phía nam lên $1$. Một tấm ván phẳng thì ở đâu cũng có cùng độ dốc về phía đông. Vậy không tấm ván nào chạm đủ chín cọc.

![Hình 1. Chín cây cọc sau nhà gỗ. Bản đồ ghi mỗi cây nhô lên bao nhiêu.](figs/01-vi.svg)

Một tấm ván phẳng được xác định bởi ba số: độ cao $p$ ở chỗ cọc giữa, độ dốc $q$ về phía đông và độ dốc $r$ về phía bắc. Tại $(x;\ y)$ nó có độ cao $p+qx+ry$. **Độ lệch** ở một cây cọc là độ cao của cọc trừ độ cao của ván tại đó. Sách thống kê gọi nó là **phần dư**. Độ lệch dương thì cọc nhô lên khỏi ván, độ lệch âm thì dưới ván còn một khe hở.

Mất cưa, Oliver lập tức có ý khác: tấm ván tốt nhất là tấm chạm được nhiều cọc nhất.

## Ba cây cọc và một con số

Alice thử trước với ba cây cọc, cao $1$, $1$ và $7$, và một tấm ván chỉ được nằm ngang. Khi ấy chỉ còn một số được tự do là độ cao $m$. Muốn chạm nhiều cọc nhất thì ván nằm ở độ cao $1$. Nó chạm hai cọc và lệch $6$ ở cọc thứ ba.

Mỗi độ lệch nên tính giá bao nhiêu cho phải? Không thể cứ thế cộng các độ lệch, vì khe hở chỗ này sẽ bù mất cây cọc nhô lên chỗ kia. Vậy ta lấy bình phương. Như thế lệch ít hay nhiều cũng đều phải tính, và lệch nhiều thì tính rất nặng. Đây là một cách chọn. Nếu đổi độ lệch âm thành dương rồi cộng lại thì tấm ván tốt nhất sẽ khác, và trong ví dụ này đó lại đúng là tấm của Oliver. Nhưng tổng các bình phương thì ở đâu cũng có độ dốc, nhờ thế ta lần ra được chỗ thấp nhất.

$$E(m)=(1-m)^2+(1-m)^2+(7-m)^2$$

| Độ cao $m$ của ván | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| $E(m)$ | 36 | 27 | 24 | 27 |

Độ dốc là $-2(1-m)-2(1-m)-2(7-m)=6m-18$. Nó bằng $0$ tại $m=3$, mà $3$ là trung bình cộng của $1$, $1$ và $7$. Tấm ván nằm ngang tốt nhất chẳng chạm cây cọc nào. Với bao nhiêu cọc cũng thế: độ dốc bằng $0$ khi các độ lệch cộng lại bằng $0$, và điều đó xảy ra ở trung bình cộng.

![Hình 2. Ván của Oliver màu xanh, ván tốt nhất màu cam. Bên phải là cái giá của từng độ cao.](figs/02-vi.svg)

## Mỗi tấm ván là một địa điểm

Giờ quay lại với chín cây cọc. Tấm ván đầu tiên của Oliver gác lên ba cọc phía bắc và ba cọc phía tây. Có một cọc đứng ở cả hai hàng, nên tất cả là năm cọc. Độ cao của tấm ván là $4+3x$. Ở góc đông nam nó cao $7$, trong khi cọc ở đó chỉ cao $3$. Các độ lệch khác $0$ là $-1$, $-2$, $-2$ và $-4$, nên tổng bình phương là

$$E=1+4+4+16=25.$$

Tấm thứ hai của cậu, $3+2x+y$, cũng chạm năm cọc, đó là các cọc thuộc hàng giữa theo cả hai chiều. Ở bốn góc nó lệch $1$ gang, nên $E=4$. Vậy đếm số cọc được chạm không phân biệt nổi ván tốt với ván xấu. Nếu nâng tấm thứ hai lên một phần mười gang thì nó chẳng chạm cọc nào nữa, vậy mà giá của nó chỉ là $4{,}09$.

![Hình 3. Hai tấm ván, cùng chạm năm cọc. Mỗi hình vuông to bằng bình phương độ lệch ở cây cọc ấy.](figs/03-vi.svg)

Ván thì nhiều vô số, làm sao tìm ra tấm tốt nhất? Alice nhớ đến tấm bản đồ. Một điểm trên bản đồ là hai con số, và mỗi điểm có một độ cao. Một tấm ván là ba con số $(p;\ q;\ r)$, và mỗi tấm ván có một số $E$. Vậy các tấm ván là những địa điểm của một xứ mới, và $E$ là độ cao ở xứ ấy. Ta đi tìm chỗ thấp nhất, mà ở chỗ thấp nhất mọi độ dốc đều bằng $0$.

Có ba độ dốc, vì có ba cách xê dịch một tấm ván. Giáo sư Abel nằm xuống tuyết, dưới tấm ván, và làm theo lệnh. Ông nâng ván lên một lượng nhỏ $d$ thì độ lệch ở cọc nào cũng giảm đi $d$. Sau đó ông cho độ dốc $q$ tăng thêm $d$. Mép phía đông của ván lên $d$, mép phía tây xuống $d$, còn hàng giữa đứng yên. Vậy độ lệch ở mỗi cọc giảm đi $dx$. Với độ dốc $r$ cũng thế, lần này từ nam lên bắc, và độ lệch giảm đi $dy$.

Còn bình phương thì sao? Độ lệch $m$ thành $m-d$ thì bình phương của nó thành $m^2-2md+d^2$. Khi $d$ nhỏ, phần cuối hầu như không đáng kể, nên bình phương thay đổi một lượng $-2md$. Vậy khi nâng ván, độ dốc là $-2m$. Với hai cách kia, độ dốc là $-2mx$ và $-2my$. Cộng cả chín cọc lại, ba độ dốc là

$$\begin{gathered}-2\cdot(\text{tổng các độ lệch}),\\ -2\cdot(\text{tổng của } x \text{ nhân độ lệch}),\\ -2\cdot(\text{tổng của } y \text{ nhân độ lệch}).\end{gathered}$$

Nói bằng lời, chỗ thấp nhất là nơi các độ lệch cộng lại bằng $0$, phía đông nặng bằng phía tây, phía bắc nặng bằng phía nam. Với tấm ván đầu tiên của Oliver, tổng các độ lệch là $-9$, nên độ dốc thứ nhất là $18$, và giáo sư được lệnh hạ ván xuống.

## Ba phương trình

Các độ lệch cộng lại bằng $0$ nghĩa là tổng của cọc bằng tổng của ván. Độ cao của các cọc cộng lại được $27$. Cộng độ cao $p+qx+ry$ của ván tại chín cọc thì được $9p$, vì phần chứa $x$ triệt tiêu giữa tây và đông, phần chứa $y$ triệt tiêu giữa nam và bắc. Vậy phương trình thứ nhất là $9p=27$.

Với phương trình thứ hai, ta nhân với $x$ rồi mới cộng. Phía đông được nhân với $1$, hàng giữa với $0$, phía tây với $-1$, tức là lấy phía đông trừ phía tây. Các cọc cho $(7+5+3)-(1+1+1)=12$. Ba chỗ của tấm ván ở phía đông cộng lại được $3p+3q$, ở phía tây được $3p-3q$, hiệu của chúng là $6q$. Với phương trình thứ ba, phía bắc trừ phía nam được $12-6=6$, và cũng tính như trên, tấm ván cho $6r$.

$$9p=27,\qquad 6q=12,\qquad 6r=6.$$

Vậy $p=3$, $q=2$, $r=1$. Tấm ván thứ hai mà Oliver gặp may tìm được thỏa mãn cả ba phương trình. Chúng có tên là **hệ phương trình chuẩn**. Ở đây mỗi phương trình chỉ có một ẩn vì các cọc đứng rất đều quanh cọc giữa. Thường thì phương trình nào cũng có đủ các ẩn, và ta giải chúng như trong Quyển A1.

Cách làm này không cần biết các con số có phải của cọc hay không. Một củ khoai của bác giữ nhà gỗ nảy mầm trên bậu cửa sổ, và Alice đã đo cái mầm ba ngày liền: $2$, $3$ rồi $7$ xentimét. Không đường thẳng nào đi qua cả ba điểm ấy. Cô lấy ngày giữa làm gốc, $x=-1,0,1$, rồi tìm đường thẳng tốt nhất $p+qx$. Vẫn những tổng như trên cho $3p=12$ và $2q=7-2$, nên $p=4$ và $q=2{,}5$. Vậy mỗi ngày mầm dài thêm chừng $2{,}5$ xentimét, và hôm sau, $x=2$, có thể đoán nó dài khoảng $9$ xentimét. Muốn vẽ một đường thẳng qua các số đo đủ loại, người ta cũng làm như thế.

![Hình 4. Tấm ván tốt nhất. Hai góc có cọc nhô lên một gang, hai góc có cọc thấp hơn ván một gang. Ở các chấm đen, ván chạm cọc.](figs/04-vi.svg)

## Đó có đúng là chỗ thấp nhất?

Mọi độ dốc bằng $0$ thì chưa nói được nhiều, ta biết thế từ vụ tấm biển dựng trong chỗ trũng. Có thể hỏi các độ cong, nhưng ở đây ta nhìn được cả xứ ấy cùng một lúc. Lấy tấm ván tốt nhất rồi cộng thêm $a$, $b$, $c$ vào ba số của nó. Khi ấy độ lệch ở mỗi cọc giảm đi $a+bx+cy$. Bình phương rồi cộng, ta được ba phần. Phần thứ nhất là tổng cũ, bằng $4$. Phần thứ hai là $-2$ lần tổng của (độ lệch nhân lượng thay đổi), và nó bằng $0$, vì hệ phương trình chuẩn nói đúng điều đó cho từng số $a$, $b$, $c$. Phần thứ ba là tổng bình phương của các lượng thay đổi, mà tổng các bình phương không bao giờ âm. Với chín cọc của ta thì

$$E(3+a,2+b,1+c)=4+9a^2+6b^2+6c^2.$$

Vậy mọi tấm ván khác đều đắt hơn, dù ở gần hay ở xa. Câu hỏi con dê để lại đã có lời đáp: có một tấm ván tốt nhất, và chỉ một. Ta không cần đến hàng rào, vì mặt đất này là một cái bát trải rộng đến vô tận.

Với những cây cọc bất kỳ, hai phần đầu cũng ra như vậy. Cho nên tấm ván nào có ba độ dốc bằng $0$ thì luôn là tấm tốt nhất. Nhưng nó có luôn là tấm duy nhất không? Phần thứ ba chỉ bằng $0$ khi lượng thay đổi bằng $0$ ở từng cây cọc. Nếu các cọc đứng trên một đường thẳng thì có một cách thay đổi như thế: quay tấm ván quanh đường thẳng ấy, chẳng cọc nào hay biết. Lúc đó cái bát biến thành cái máng nước. Tấm ván nào nằm trên đường thấp nhất của lòng máng cũng là tấm tốt nhất, và hệ phương trình chuẩn có vô số nghiệm.

![Hình 5. Xứ của các tấm ván có p = 3. Bên trái là chín cọc, bên phải chỉ còn ba cọc ở hàng giữa từ tây sang đông. Ở đó, các tấm ván tốt nhất làm thành đường xanh.](figs/05-vi.svg)

Nếu chỉ có ba cọc không thẳng hàng thì có một tấm ván chạm cả ba, và giá trị nhỏ nhất của $E$ là $0$. Vì thế ghế ba chân không bao giờ cập kênh. Cũng nên biết một chỗ yếu của các bình phương: chỉ cần một cây cọc đo sai nhiều là nó kéo cả tấm ván về phía mình, vì bình phương của nó quá lớn.

## Con đường đã đi

![Hình 6. Từ một tấm ván đến tấm ván tốt nhất.](figs/06-vi.svg)

Có hai cây cọc dài quá mặt ván. Bác giữ nhà gỗ khoan hai cái lỗ cho chúng thò lên, đóng đinh tấm ván rồi gọi con dê. Nó ngắm cái mái một lúc. Sau đó nó trèo lên mái, đi đến góc đông bắc là góc cao nhất, và gác cằm lên đầu cây cọc nhô ra ở đó. Alice vẫn nghĩ về mấy phương trình. Chúng thật tử tế, mỗi phương trình chỉ có một ẩn. Trên những mặt đất khác, trong độ dốc có thể có sin, có lũy thừa bậc sáu, hoặc chẳng ai biết công thức nào cả. Muốn đi xuống mà không giải nổi một phương trình nào thì phải làm sao?

## Bí mật toán học

> **Tổng bình phương:** $E(\mathbf u)=\|A\mathbf u-\mathbf h\|^2$. Ở đây $\mathbf u$ gồm các số chưa biết của tấm ván, $\mathbf h$ gồm các độ cao đo được, và mỗi cây cọc cho một hàng của $A$.
>
> **Gradient và độ cong:** $\nabla E(\mathbf u)=2A^{\mathsf T}(A\mathbf u-\mathbf h)$, còn ma trận Hesse ở mọi nơi là $2A^{\mathsf T}A$.
>
> **Nghiệm bình phương tối thiểu:** $E$ đạt giá trị nhỏ nhất tại $\mathbf u$ khi và chỉ khi $A^{\mathsf T}A\,\mathbf u=A^{\mathsf T}\mathbf h$. Đó là hệ phương trình chuẩn.
>
> **Chỉ có một:** nếu các cột của $A$ độc lập tuyến tính thì $A^{\mathsf T}A$ xác định dương và có đúng một nghiệm.

Với các cọc của ta, $\mathbf u=(p;\ q;\ r)$, và cây cọc tại $(x;\ y)$ cho hàng $(1;\ x;\ y)$. Vậy $A\mathbf u$ liệt kê chín độ cao của tấm ván. Viết từ góc tây bắc đến góc đông nam, cùng với ba tổng trong truyện, ta có

$$A=\begin{pmatrix}1&-1&1\\1&0&1\\1&1&1\\1&-1&0\\1&0&0\\1&1&0\\1&-1&-1\\1&0&-1\\1&1&-1\end{pmatrix},\quad \mathbf h=\begin{pmatrix}1\\4\\7\\1\\3\\5\\1\\2\\3\end{pmatrix}$$

và

$$A^{\mathsf T}A=\begin{pmatrix}9&0&0\\0&6&0\\0&0&6\end{pmatrix},\quad A^{\mathsf T}\mathbf h=\begin{pmatrix}27\\12\\6\end{pmatrix}.$$

Hệ phương trình nói rằng mỗi cột của $A$, nhân từng chỗ với các độ lệch rồi cộng lại, thì được $0$. Vậy danh sách độ lệch vuông góc với mỗi cột. Tên tiếng Anh là normal equations, và "normal" vốn là một từ cũ có nghĩa là vuông góc. $A^{\mathsf T}$ là $A$ sau khi đổi hàng thành cột, còn $\|\;\|^2$ là tổng bình phương của mọi thành phần. Lý do của khung trên chính là tổng ba phần trong truyện: nếu $\mathbf u$ là nghiệm của hệ thì $E(\mathbf u+\mathbf k)=E(\mathbf u)+\|A\mathbf k\|^2$. Các cột độc lập khi $A\mathbf k=\mathbf 0$ chỉ xảy ra với $\mathbf k=\mathbf 0$, nghĩa là thay đổi nào cũng có một cây cọc nhận ra.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Độ lệch | Cọc trừ ván | Nói ván sai bao nhiêu ở một chỗ |
| Tổng bình phương | Các hình vuông trên bản đồ | Một con số cho cả tấm ván |
| Hệ phương trình chuẩn | Đông nặng bằng tây | Tìm tấm ván tốt nhất |
| Trung bình cộng | Ván nằm ngang trên 1, 1, 7 | Ví dụ nhỏ nhất |
| Cái máng nước | Các cọc thẳng hàng | Thấy khi nào có nhiều tấm ván tốt nhất |

## Thử nghĩ xem

1. Bốn cây cọc đứng ở các góc $(-1;\ -1)$, $(1;\ -1)$, $(-1;\ 1)$ và $(1;\ 1)$, cao lần lượt $1,1,1,5$. Tấm ván nào tốt nhất và giá của nó là bao nhiêu?
2. Vì sao với ba cọc không thẳng hàng, tấm ván tốt nhất luôn có $E=0$?
3. Oliver đọc nhầm cây cọc ở góc đông bắc, ghi $16$ thay cho $7$. Tấm ván tốt nhất thay đổi thế nào?

::: {.answers}
**Lời giải.** 1. $4p=8$, $4q=6-2$ và $4r=6-2$, nên tấm ván là $2+x+y$. Các độ lệch là $1,-1,-1,1$, và $E=4$. 2. Qua ba điểm không thẳng hàng có đúng một mặt phẳng. Ở đây nó không bao giờ dựng đứng, vì không có cọc nào ở ngay phía trên cọc khác. Vậy mọi độ lệch có thể cùng bằng $0$, mà $E$ thì không thể nhỏ hơn $0$. 3. Ba tổng trở thành $36$, $21$ và $15$. Vậy $p=4$, $q=\frac72$ và $r=\frac52$. Một số sai đã làm cả ba số thay đổi.
:::

## Ghi chú lịch sử

**Hai mươi bảy phương trình cho một đốm trên Mặt Trăng.** Mặt Trăng hơi lắc lư. Tobias Mayer muốn biết nó lắc bao nhiêu, nên từ tháng 4 năm 1748 đến tháng 3 năm 1749 ông đo đi đo lại miệng hố Manilius. Trong bài viết năm 1750, ông có hai mươi bảy phương trình mà chỉ có ba ẩn. Ông không vứt đi hai mươi tư phương trình. Ông chia chúng thành ba nhóm, mỗi nhóm chín phương trình, cộng từng nhóm lại rồi giải ba phương trình thu được. Đó chưa phải quy tắc của ta, vì trong mỗi nhóm độ lệch nào cũng được tính như nhau và chẳng có bình phương nào. Nhưng nhu cầu thì giống: nhiều cọc mà chỉ có một tấm ván.

*Nguồn: HistData, "Mayer's Data on the Libration of the Moon", theo S. M. Stigler, The History of Statistics, 1986, và MacTutor, "Tobias Mayer".*

---
title: Cỗ máy giữ nguyên khoảng cách
form: 2
quote: "Tôi cân vẫn nặng y như lúc sáng, thế mà cái khuôn làm như không quen."
by: "Người bánh gừng, sau lần chạy máy thứ nhất"
---

Cái khuôn thiếc trong bếp giáo sư Abel già hơn cả giáo sư, và ngần ấy năm khuôn chưa một lần nhìn nhầm người bánh gừng. Bánh nướng xong, người ta úp khuôn lên. Vừa khít thì là người bánh gừng. Không vừa thì chỉ còn là một miếng bánh quy méo.

Chiều nay mười một người bánh đã nằm ngay ngắn trên khay, chỉ người thứ mười hai không còn chỗ, vì cậu ta nằm ngang. Phải xoay cậu ta lại. Nhưng bánh còn mềm, lấy ngón tay mà đẩy thì lại thêm một miếng bánh quy méo. May sao bây giờ đã có máy làm việc ấy: bác William vừa đóng xong, bằng mớ đồng thau còn thừa từ cái lán.

Máy có một mặt gỗ sồi kẻ ô, phía trước là hai cây kim đồng như kim đồng hồ, nhưng chỉ tới đâu cũng được, dài bao nhiêu cũng được. Điểm giữa mặt gỗ bao giờ cũng ở yên. Kim thứ nhất cho biết điểm $(1;0)$ sẽ đi đâu, kim thứ hai cho biết điểm $(0;1)$ sẽ đi đâu. Máy chỉnh được bấy nhiêu, mà bấy nhiêu là đủ. Điểm $(3;4)$ cách điểm giữa ba bước theo hướng này và bốn bước theo hướng kia, nên sẽ đến ba lần kim thứ nhất cộng bốn lần kim thứ hai. Một cỗ máy như vậy là một ma trận, và hai cây kim là hai cột của ma trận ấy (chương 3).

"Các cháu cứ chỉnh tùy thích," giáo sư nói. "Miễn là lúc ra cậu ta y như lúc vào, chỉ xoay đi thôi."

Cái khuôn thiếc sẽ làm trọng tài. Khuôn vừa khi khoảng cách giữa hai điểm bất kỳ trên người bánh vẫn như trước. Phải để hai cây kim thế nào mới được như vậy?

![Hình 1. Mặt gỗ kẻ ô, hai cây kim đồng và người bánh gừng. Rốn cậu ta là một quả nho khô, nằm đúng điểm giữa.](figs/01-vi.svg)

## Không mất một vụn bánh nào

Oliver biết một con số nghe như sinh ra cho việc này. Định thức cho biết diện tích lớn lên bao nhiêu lần (chương 7). Cậu không muốn có gì thay đổi, nên cậu muốn định thức bằng $1$. Cậu để yên kim thứ nhất ở $(1;0)$ và đặt kim thứ hai ở $(1;1)$:

$$S=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad\det S=1\cdot1-0\cdot1=1$$

Người bánh chui ra xiêu vẹo, như đang đi ngược gió. Cậu ta vẫn dày như trước, nên cứ đem cân là biết diện tích. Giáo sư đặt cậu ta lên cân, không mất một vụn nào. Nhưng khuôn không vừa.

![Hình 2. Máy thứ nhất. Bột vẫn nhiều như trước, nhưng người bánh ngả ra ngoài khuôn.](figs/02-vi.svg)

Định thức chỉ đếm bột bánh. Khoảng cách thì định thức không biết, mà trong các khoảng cách, cái đã dài ra, cái đã ngắn lại. Hai điểm $(1;1)$ và $(-1;1)$ trước đó cách quả nho khô bằng nhau. Bây giờ điểm thứ nhất nằm ở tổng của hai cây kim, là $(2;1)$, điểm thứ hai nằm ở hiệu của chúng, là $(0;1)$. Bình phương hai độ dài ấy là $5$ và $1$. Chênh lệch $4$ là do tích vô hướng của hai cây kim, ở đây bằng $1$. Gọi hai cây kim là $\mathbf u$ và $\mathbf v$ thì bình phương độ dài của tổng là $\|\mathbf u\|^2+\|\mathbf v\|^2+2\langle\mathbf u,\mathbf v\rangle$, còn với hiệu thì số hạng cuối mang dấu trừ. Ngoài ra mọi thứ như nhau, nên hai bình phương chênh nhau đúng bốn lần tích vô hướng. Vậy tổng và hiệu chỉ dài bằng nhau khi hai cây kim vuông góc, mà hai cây kim này thì không.

## Vuông góc rồi mà vẫn quá to

Thế là hai cây kim được chuyển tới $(1;1)$ và $(-1;1)$. Tích của chúng là $-1+1=0$. Lần này người bánh xoay đi $45$ độ, tay chân đâu ra đấy, chỉ có điều to kềnh. Cái khuôn nằm gọn trên bụng cậu ta như con tem trên phong bì. Cái cân thì chẳng nhận ra gì, vì cậu ta choán diện tích gấp đôi mà mỏng đi một nửa.

![Hình 3. Máy thứ hai. Mọi khoảng cách dài ra cùng một số lần, và cậu ta choán diện tích gấp đôi.](figs/03-vi.svg)

Giáo sư khen cỗ máy này rất hợp với những hôm đông khách. Nhưng máy vẫn sai. Kim nào cũng dài $\sqrt2\approx1{,}41$, nên mũi tên nào cũng dài gấp $1{,}41$ lần. Điểm $(1;0)$ sẽ tới đầu kim thứ nhất. Muốn điểm ấy vẫn cách quả nho khô đúng $1$ thì kim phải dài $1$, và kim thứ hai cũng vậy.

Vậy có hai điều kiện: dài $1$ và vuông góc. Đó chính là những cây thước hoàn hảo bên bờ ao vịt. Cô bé Alice đặt hai cây kim ở $(\tfrac35;\tfrac45)$ và $(-\tfrac45;\tfrac35)$:

$$Q=\frac15\begin{pmatrix}3&-4\\4&3\end{pmatrix}$$

Người bánh ra, xoay đi khoảng $53$ độ. Cái khuôn úp xuống, kêu tách một tiếng.

| Khoảng cách từ quả nho khô tới | lúc đầu | máy thứ nhất | máy thứ hai | máy thứ ba |
|---|---:|---:|---:|---:|
| (1; 0) | 1 | 1 | 1,41 | 1 |
| mũi, (0; 1) | 1 | 1,41 | 1,41 | 1 |
| bàn tay giơ lên, (1; 1) | 1,41 | 2,24 | 2 | 1,41 |
| (−1; 1) | 1,41 | 1 | 2 | 1,41 |

![Hình 4. Máy thứ ba. Hai cây kim là hai cây thước hoàn hảo, và khuôn vừa khít.](figs/04-vi.svg)

## Vì sao đâu đâu khuôn cũng vừa

Bốn điểm đâu phải là tất cả. Oliver đã có lần tin vào ba cột mốc, nên cậu hỏi ngay những điểm còn lại thì sao. Lý do cũng ở bờ ao. Mũi tên $(x_1;x_2)$ đi tới $x_1\mathbf q_1+x_2\mathbf q_2$. Đo bằng những cây thước hoàn hảo thì bình phương các tọa độ cộng lại bằng bình phương độ dài, nên bình phương độ dài của mũi tên mới là $x_1^2+x_2^2$. Mũi tên cũ cũng đúng như thế.

Điều này đúng cho mọi mũi tên, kể cả mũi tên nối cái mũi với bàn tay giơ lên. Mũi tên ấy là hiệu của hai điểm, mà ma trận đưa hiệu của hai điểm cũ tới hiệu của hai điểm mới. Vậy mọi khoảng cách đều giữ nguyên. Các góc cũng giữ nguyên theo, vì tam giác đã biết ba cạnh thì không còn được chọn góc nào nữa. Mà khoảng cách và góc đều như cũ thì khuôn phải vừa. Ít ra lúc ấy cả bàn đều tin thế.

Diện tích cũng giữ nguyên vì lẽ ấy. Ba cạnh đã định thì tam giác đã định, diện tích cũng định theo, mà cả người bánh thì cắt được thành những tam giác nhỏ.

Một ma trận vuông có các cột là những cây thước hoàn hảo, nghĩa là các cột trực chuẩn, được gọi là **ma trận trực giao**. Cái tên hơi khiêm tốn. Tên ấy chỉ nhắc tới góc vuông, nhưng độ dài $1$ cũng là điều bắt buộc. Cả hai điều kiện nằm gọn trong bảng các tích, và bảng ấy phải là ma trận đơn vị:

$$Q^{\mathsf T}Q=\begin{pmatrix}1&0\\0&1\end{pmatrix}=I$$

Với máy thứ nhất, bảng các tích có hai hàng $(1;1)$ và $(1;2)$, với máy thứ hai là $(2;0)$ và $(0;2)$. Nhìn bảng là biết ngay điều mà cái khuôn đã phát hiện.

## Đường về

Người bánh đã bị xoay sang trái, còn chỗ trống trên khay lại cần cậu ta xoay sang phải. Vậy trước hết phải đưa cậu ta về như cũ. Đưa về nghĩa là cần một cỗ máy làm ngược lại máy kia, mà từ những chương trước ta đã biết, tìm một ma trận nghịch đảo có khi mất cả buổi tối.

Ở đây thì không mất gì. Hãy đọc lại công thức vừa rồi. Nhân hai ma trận là cho hai cỗ máy chạy nối nhau, còn $I$ là cỗ máy không làm gì. Vậy chạy $Q$ rồi chạy $Q^{\mathsf T}$ thì như chưa làm gì. Cỗ máy cho đường về chính là $Q^{\mathsf T}$, chỉ cần đổi hàng thành cột. Hai cây kim lúc ấy chỉ tới $(\tfrac35;-\tfrac45)$ và $(\tfrac45;\tfrac35)$. Với máy thứ nhất, mẹo này hỏng, vì đường về của máy ấy có hai kim $(1;0)$ và $(-1;1)$, không phải là $S^{\mathsf T}$.

Với ma trận vuông, làm theo thứ tự kia cũng được, $QQ^{\mathsf T}=I$, vì ma trận nghịch đảo chạy trước hay chạy sau cũng gỡ lại được (chương 3). Vậy các hàng cũng là những cây thước hoàn hảo.

Với ma trận không vuông thì phải cẩn thận. Giáo sư để bánh nguội trên một cái giá nghiêng, và có một cỗ máy khác đặt bánh lên đó. Máy này nhận hai số, là một điểm trên mặt gỗ, rồi cho ra ba số, là một điểm trong căn bếp. Hai cây kim của máy là $\tfrac13(2;-2;1)$ và $\tfrac13(1;2;2)$, và đó cũng là hai cây thước hoàn hảo. Vì vậy lên giá rồi người bánh vẫn giữ mọi khoảng cách.

Đường về thì nhận ba số, cho ra hai: $Q^{\mathsf T}$ lấy tích với từng cây kim. Người bánh theo đường ấy mà về lại mặt gỗ. Nhưng thử cho một con ruồi đang bay giữa bếp đi qua $Q^{\mathsf T}$, rồi qua $Q$. Con ruồi không về lại chỗ đang bay. Nó đậu trên giá, ở đúng hình chiếu của mình, vì $Q$ đưa gì ra cũng đặt trên mặt giá. Ở đây $QQ^{\mathsf T}$ không phải là $I$, nên chỉ ma trận vuông mới được mang tên "trực giao".

![Hình 5. Cỗ máy có hai cây kim trong không gian đặt người bánh lên giá nghiêng. Dáng người vẫn y nguyên. Con ruồi đi qua cả hai máy thì đậu xuống mặt giá.](figs/05-vi.svg)

## Bàn tay bên kia

Trên mặt gỗ có bao nhiêu cỗ máy trực giao? Kim thứ nhất muốn chỉ đi đâu cũng được, miễn là dài $1$. Giả sử kim ấy chỉ tới $(\tfrac35;\tfrac45)$. Kim thứ hai phải vuông góc với kim thứ nhất và cũng dài $1$, nên chỉ còn đúng hai vị trí.

![Hình 6. Đặt xong kim thứ nhất, kim thứ hai chỉ còn hai vị trí để chọn.](figs/06-vi.svg)

Một vị trí thì ta biết rồi. Alice thử vị trí kia, $(\tfrac45;-\tfrac35)$. Mọi khoảng cách đều đúng, vậy mà xoay kiểu gì khuôn cũng không vừa. Từ trước đến giờ người bánh vẫn giơ tay trái, còn bây giờ cậu ta giơ tay phải.

Cô nghĩ một lát, lật ngửa cái khuôn lại, và khuôn vừa khít.

![Hình 7. Máy thứ tư lật người bánh qua đường đứt nét. Bây giờ cậu ta giơ tay bên kia.](figs/07-vi.svg)

Máy này không xoay mà **lật**. Sách phổ thông gọi đó là phép đối xứng trục, truyện sau sẽ gọi là phép phản xạ: ba tên, một việc. Đường thẳng theo hướng $(2;1)$ ở yên: hai lần kim thứ nhất cộng một lần kim thứ hai là $(\tfrac{10}5;\tfrac55)$, lại đúng $(2;1)$. Mọi thứ khác thì sang phía bên kia đường ấy, như trong gương. Định thức nhận ra ngay điều đó. Ma trận trực giao giữ nguyên mọi diện tích, nên định thức chỉ có thể là $1$ hoặc $-1$, và dấu của định thức cho biết người bánh đang ngửa hay sấp.

| | phép quay | phép lật |
|---|---|---|
| Kim thứ hai | quay kim thứ nhất sang trái một góc vuông | quay kim thứ nhất sang phải một góc vuông |
| Định thức | 1 | −1 |
| Cái khuôn | vừa | lật khuôn lại mới vừa |
| Cái gì ở yên | chỉ có điểm giữa, trừ khi không quay chút nào | cả một đường thẳng, là tấm gương |
| Làm hai lần | góc quay gấp đôi | như chưa làm gì |

Trên mặt gỗ không có loại thứ ba, vì kim thứ hai không có vị trí thứ ba. Và chỉ quay thôi thì quay mãi cũng không thành lật: các máy chạy nối nhau thì định thức nhân với nhau (chương 7), mà $1\cdot1$ vẫn là $1$. Muốn lật thì phải nhấc người bánh lên khỏi bàn.

Trong không gian cũng vậy, quay mãi vẫn chỉ là quay. Hãy xoay quả táo quanh tâm của nó, hướng này rồi hướng kia, bao nhiêu lần cũng được. Cuối cùng thế nào cũng có một đường thẳng qua tâm mà mọi điểm trên đó nằm đúng như lúc đầu. Có thể xiên một cái que đan theo đường ấy, rồi chỉ quay một lần quanh que là được đúng kết quả kia. Vì sao bao giờ cũng có đường ấy thì xem câu đố 4.

::: {.verse}
**Lời phán của cái khuôn**

| Xoay xuôi xoay ngược mặc lòng,
| Khuôn đem ướm lại vẫn không lệch gì.
| Có khi sấp mặt quay đi,
| Khuôn kia cũng lật tức thì là vừa.
| Đẩy nghiêng, kéo giãn, xin thưa:
| Bánh kia khuôn nọ chẳng ưa nhau nào.
:::

## Một vụn bánh, một nghìn lần

Không làm bánh thì cỗ máy này dùng để làm gì? Dùng cho mọi thứ phải xoay đi xoay lại: tấm ảnh trên màn hình, cánh tay rô-bốt, một phép tính dài. Giả sử một vụn bánh nằm cao hơn vị trí của mình một phần nghìn đơn vị. Máy coi mũi tên nhỏ ấy như mọi mũi tên khác. Máy trực giao giữ nguyên độ dài của mũi tên ấy, chạy một lần hay một nghìn lần cũng thế, còn hai máy kia thì không.

| Số lần chạy | vụn bánh trong máy thứ nhất | trong máy thứ hai | trong máy thứ ba |
|---:|---:|---:|---:|
| 0 | 0,001 | 0,001 | 0,001 |
| 20 | 0,020 | 1,024 | 0,001 |
| 1000 | 1,000 | lớn hơn cả căn bếp | 0,001 |

![Hình 8. Một sai số nhỏ, sau hai mươi lần chạy thì ra sao. Đường của máy thứ hai ra khỏi hình sau chín lần. Chỉ trong máy thứ ba sai số vẫn nhỏ như lúc đầu.](figs/08-vi.svg)

Không cỗ máy đồng thau nào chính xác tuyệt đối, còn máy tính thì làm tròn số. Vì vậy mỗi lần chạy có thể thêm một sai số nhỏ mới. Nhưng sai số cũ không bị phóng to, và nhờ thế nhiều phép tính dài trên máy tính được ghép từ những ma trận trực giao. Truyện sau sẽ kể một phép tính như vậy.

## Con đường đã đi

![Hình 9. Từ một người bánh xiêu vẹo đến cỗ máy chạy ngược lại được.](figs/09-vi.svg)

Vậy đó là việc của một cỗ máy có các cột là những cây thước hoàn hảo: đưa mọi vật đi chỗ khác mà không làm vật nào đổi hình dạng. Người bánh thứ mười hai được xoay về đúng chiều và nằm cùng hàng với các bạn cho tới bốn giờ. Người bánh xiêu vẹo ăn cũng ngon y như vậy.

Lúc ra về, Alice và Oliver đi ngang tấm biển chỉ đường ngoài hành lang. Trên biển ghi "Lối ra vườn", nhưng từ ngày bác William treo lên, tấm biển cứ chỉ xiên lên trên, như thể vườn ở trên gác mái. Chắc chắn có một cỗ máy xoay được biển về nằm ngang, nhưng muốn đặt hai cây kim thì phải biết góc. Ngoài hành lang không có thước đo góc, chỉ có một tấm gương cao. Một tấm gương có đưa được tấm biển về nằm ngang không?

## Bí mật toán học

> **Ma trận trực giao** là ma trận vuông $Q$ có các cột trực chuẩn. Viết gọn: $Q^{\mathsf T}Q=I$. Khi đó
>
> $$\langle Q\mathbf x,Q\mathbf y\rangle=\langle\mathbf x,\mathbf y\rangle,\qquad\|Q\mathbf x\|=\|\mathbf x\|,\qquad Q^{-1}=Q^{\mathsf T}$$
>
> với mọi $\mathbf x,\mathbf y$. Tích của hai ma trận trực giao cũng là ma trận trực giao, và $\det Q=\pm1$.
>
> **Trong mặt phẳng** có đúng hai loại:
>
> $$\begin{pmatrix}c&-s\\s&c\end{pmatrix}\ \text{(quay)},\qquad\begin{pmatrix}c&s\\s&-c\end{pmatrix}\ \text{(lật)},\qquad c^2+s^2=1$$
>
> **Nếu $Q$ có số hàng nhiều hơn số cột** và $Q^{\mathsf T}Q=I$ thì $Q$ vẫn giữ nguyên độ dài, nhưng $QQ^{\mathsf T}\ne I$. Tích này là phép chiếu lên không gian cột.

$Q^{-1}$ là cỗ máy cho đường về, còn $\pm1$ nghĩa là "$1$ hoặc $-1$". Cặp số $(c;s)$ là kim thứ nhất. Công thức đầu tiên nói rằng tích trong không đổi, mà độ dài và góc đều tính ra từ tích trong.

## Sổ tay của Alice

| Ý chính | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ma trận trực giao | Cái khuôn úp xuống kêu tách một tiếng | Đưa vật đi mà không làm đổi hình dạng |
| $Q^{\mathsf T}Q=I$ | Hai cây kim đồng vuông góc, dài $1$ | Kiểm tra máy mà không cần thử mọi điểm |
| $Q^{-1}=Q^{\mathsf T}$ | Người bánh về lại chỗ cũ | Làm ngược lại mà không mất công |
| $\det Q=1$ | Cậu ta vẫn giơ tay ấy | Nhận ra phép quay |
| $\det Q=-1$ | Phải lật cái khuôn | Nhận ra phép lật |
| $\lVert Q\mathbf e\rVert=\lVert\mathbf e\rVert$ | Vụn bánh vẫn chỉ là vụn bánh | Yên tâm tính những phép tính dài |

## Thử nghĩ xem

1. Máy nào sau đây trực giao? Máy thứ nhất có hai kim $(\tfrac5{13};\tfrac{12}{13})$ và $(-\tfrac{12}{13};\tfrac5{13})$, máy thứ hai $(2;0)$ và $(0;\tfrac12)$, máy thứ ba $(0;1)$ và $(1;0)$.
2. Máy thứ nhất ở câu 1 đã đưa một vụn bánh tới $(13;26)$. Trước đó vụn bánh nằm ở đâu?
3. Lật người bánh một lần, rồi lật lần nữa theo một đường thẳng khác. Có phải lật khuôn không?
4. Chuyện quả táo: cho $Q$ là ma trận trực giao $3\times3$ có $\det Q=1$. Hãy nhân $Q^{\mathsf T}(Q-I)$ ra rồi so với $Q-I$. Vậy $\det(Q-I)$ phải bằng bao nhiêu, và vì sao có một mũi tên ở yên?

::: {.answers}
**Lời giải.** 1. Máy thứ nhất và máy thứ ba. Máy thứ hai có góc vuông và định thức $1$, nhưng hai kim dài $2$ và $\tfrac12$. Máy thứ ba là phép lật. 2. Đường về là $Q^{\mathsf T}$, nên ta lấy tích với từng kim: $5+24=29$ và $-12+10=-2$. Vụn bánh nằm ở $(29;-2)$, và $29^2+2^2=13^2+26^2=845$. 3. Không. Định thức là $(-1)\cdot(-1)=1$, nên kết quả là một phép quay. 4. $Q^{\mathsf T}(Q-I)=I-Q^{\mathsf T}$, chính là $-(Q-I)$ sau khi đổi hàng thành cột. Bây giờ lấy định thức hai vế. Đổi hàng thành cột thì định thức không đổi (chương 7). Vế trái là $1\cdot\det(Q-I)$. Ở vế phải, cả ba cột đều đổi dấu, nên được $-\det(Q-I)$. Một số bằng số đối của chính số ấy thì là số $0$. Vậy $Q-I$ đưa một mũi tên nào đó khác $\mathbf 0$ tới $\mathbf 0$, và $Q$ để yên mũi tên ấy. Trong mặt phẳng chỉ có hai cột, hai dấu trừ khử nhau, nên không suy ra được gì.
:::

## Ghi chú lịch sử

**Đường thẳng trong quả cầu.** Quả táo và cái que đan là một định lý của Leonhard Euler. Ông viết ra năm 1775, và năm sau định lý được in trong tập kỷ yếu của Viện Hàn lâm Petersburg. Theo ông, dù quay một quả cầu quanh tâm theo cách nào, bao giờ cũng tìm được một đường kính mà ở vị trí mới vẫn giữ hướng như ở vị trí cũ. Nói theo lối của ta: mỗi ma trận trực giao $3\times3$ có định thức $1$ là một phép quay quanh một trục. Đã quay bao nhiêu lần để tới đó thì cũng vậy.

*Nguồn: L. Euler, "Formulae generales pro translatione quacunque corporum rigidorum" (E478), Novi Commentarii academiae scientiarum Petropolitanae 20 (1776), 189 đến 207.*

**Có tên trước khi có định nghĩa.** Charles Hermite dùng cụm từ "ma trận trực giao" năm 1854. Mãi đến năm 1878 Georg Frobenius mới công bố một định nghĩa chặt chẽ. Như vậy cái tên đã được in ra hai mươi tư năm trước khi có bài báo nói rõ tên ấy nghĩa là gì. Ngày nay định nghĩa ấy chỉ là một dòng ngắn, $Q^{\mathsf T}Q=I$, và cầm bút chì là thử được.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", mục chữ O, MacTutor, Đại học St Andrews.*

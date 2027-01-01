---
title: Tự đấu với chính mình
form: 2
quote: "Tối qua tớ chơi cờ với chính tớ. Tớ về nhì."
by: "Oliver"
---

Trên máy đo treo một mẩu giấy ghi "Hỏng". Ngay bên dưới là mẩu giấy thứ hai, nét chữ của bà thợ lát nền: "Không hỏng. Dùng sai cách."

Oliver muốn biết ai đúng, bèn đứng lên máy. Cậu đẩy cả hai đế đồng tới trước một bước, kim vẫn ở số $0$. Cậu đẩy cả hai sang phải, cả hai lùi lại, cả hai đi chéo: vẫn $0$. Đẩy dài cũng vậy, đẩy ngắn cũng vậy. "Hỏng," Oliver nói, rồi gạch chân luôn chữ ấy trên mẩu giấy thứ nhất.

Tấm biển của máy này là $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$. Chân trái đặt mũi tên $\mathbf u=(u_1;\ u_2)$, chân phải đặt mũi tên $\mathbf v=(v_1;\ v_2)$ thì máy chỉ

$$B(\mathbf u,\mathbf v)=u_1v_2-u_2v_1.$$

Alice thì đọc mẩu giấy thứ hai chậm hơn. "Đưa chân trái cho tớ," cô bảo. Cô đặt chân trái của Oliver vào $(3;\ 1)$, chân phải vào $(1;\ 2)$, trông cậu như người đang bước xuống thuyền. Kim nhảy đến $3\cdot2-1\cdot1=5$. Rồi cậu phải bắt chéo chân để đổi hai mũi tên cho nhau, và kim nhảy sang $-5$. Đến lúc cậu ngã chổng kềnh, hai đế đồng trượt cùng một phía, kim lại về $0$.

## Năm cái gì?

Vẽ hai mũi tên từ cùng một điểm rồi dựng thành hình bình hành. Nó nằm vừa trong một khung $4$ nhân $3$. Phần khung còn thừa gồm hai tam giác diện tích $\frac32$, hai tam giác diện tích $1$ và hai ô vuông diện tích $1$, mà $12-3-2-2=5$. Vậy máy này đo diện tích. Diện tích ấy còn có dấu: đi đường ngắn từ mũi tên thứ nhất sang mũi tên thứ hai mà phải rẽ trái thì là cộng, phải rẽ phải thì là trừ.

![Hình 1. Hình bình hành dựng trên (3; 1) và (1; 2) nằm trong khung. Rẽ trái từ u sang v thì được 5, còn từ v sang u thì cũng diện tích ấy được tính là −5.](figs/01-vi.svg)

Nếu hai mũi tên trùng nhau thì sao? Hình bình hành bị ép dẹp lép, và diện tích của nó là $0$. Máy có hỏng bao giờ đâu. Nó so hai mũi tên với nhau, còn Oliver từ đầu đến giờ chỉ đưa cho nó có một.

Một dạng song tuyến tính có $B(\mathbf v,\mathbf v)=0$ với mọi vector $\mathbf v$ gọi là **dạng thay phiên**. Trong đời thường, người ta thay phiên nhau trực nhật. Ở đây hai mũi tên thay chỗ cho nhau, và dấu cũng thay theo. Chẳng cần đặt thêm điều kiện, tính chất ấy tự khắc có. Đặt tổng $\mathbf u+\mathbf v$ dưới cả hai chân:

$$0=B(\mathbf u+\mathbf v,\mathbf u+\mathbf v)=B(\mathbf u,\mathbf v)+B(\mathbf v,\mathbf u).$$

Hai số chỉ còn lại đều bằng $0$ nên không cần viết. Vậy $B(\mathbf v,\mathbf u)=-B(\mathbf u,\mathbf v)$. Đường chéo chính của tấm biển toàn số $0$, còn hai số nằm đối xứng qua đường chéo thì đối nhau.

Đi ngược lại có được không? Nếu lần nào đổi chỗ dấu cũng đổi thì $B(\mathbf v,\mathbf v)=-B(\mathbf v,\mathbf v)$, nên hai lần số chỉ bằng $0$. Nếu trong trường ấy $1+1$ khác $0$, như với phân số, thì bản thân số chỉ cũng bằng $0$. Trên đồng hồ có hai giờ thì chưa chắc: ở đó $1+1=0$, và máy đo $u_1v_1$ vẫn đổi dấu, vì $1$ và $-1$ là cùng một giờ, thế mà $(1;\ 0)$ đo với chính nó lại được $1$. Vì vậy định nghĩa nói về $B(\mathbf v,\mathbf v)$ chứ không nói về dấu.

::: {.verse}
**Máy đo cho hai người**

| Hai chân cùng một hướng đi,
| Cái kim chẳng nhích tí gì, lạ không?
| Xoay riêng một chiếc mà trông:
| Năm viên gạch nhỏ nằm trong khung này.
|
| Đổi chân, vẫn số năm đây,
| Nhưng thêm một dấu trừ ngay đằng đầu.
| Một mình đừng đứng quá lâu:
| Muốn đo thì phải rủ nhau đi cùng.
:::

## Diện tích âm dùng vào việc gì

Một người đo đất đứng giữa thửa ruộng có các góc $(1;\ 1)$, $(4;\ 2)$, $(5;\ 5)$ và $(2;\ 4)$, cần biết diện tích. Ông đặt mỗi góc lên đế trái và góc kế tiếp lên đế phải, đi đủ một vòng ngược chiều kim đồng hồ.

| Từ | Đến | Số chỉ |
|---|---|---:|
| (1; 1) | (4; 2) | -2 |
| (4; 2) | (5; 5) | 10 |
| (5; 5) | (2; 4) | 10 |
| (2; 4) | (1; 1) | -2 |

Cộng lại được $16$, và diện tích là một nửa, tức là $8$. Nếu đi cùng chiều kim đồng hồ thì số chỉ nào cũng đổi dấu, và tổng là $-16$. Sao lại một nửa, và vì sao làm thế lại đúng? Mỗi số chỉ là một hình bình hành, một nửa của nó là tam giác nằm giữa $(0;\ 0)$ và một cạnh của thửa ruộng. Ở đây các cạnh ở xa cho những tam giác lớn mang dấu cộng. Các cạnh ở gần cho những tam giác nhỏ mang dấu trừ, và chúng cắt bỏ đúng phần nằm giữa $(0;\ 0)$ và thửa ruộng. Cách này tính được diện tích mọi thửa ruộng có các cạnh thẳng không cắt nhau, bao nhiêu góc cũng được.

![Hình 2. Thửa ruộng và các tam giác kẻ từ (0; 0). Hai tam giác lớn tính là cộng. Hai tam giác nhỏ có gạch sọc tính là trừ và cắt đi phần nằm ngoài.](figs/02-vi.svg)

## Thừa ra một mũi tên

Trong góc phòng có một máy đo lớn hơn, dành cho các mũi tên trong không gian. Tấm biển của nó là

$$K=\begin{pmatrix}0&1&2\\-1&0&3\\-2&-3&0\end{pmatrix}.$$

Đường chéo chính toàn số $0$, hai bên là những số đối nhau: đúng là thay phiên. Máy này cộng ba diện tích có dấu: $u_1v_2-u_2v_1$ một lần, $u_1v_3-u_3v_1$ hai lần và $u_2v_3-u_3v_2$ ba lần. Rồi Alice tìm ra mũi tên $(3;\ -2;\ 1)$. Đo với chính nó thì được $0$, chuyện ấy khỏi nói. Nhưng đo với $(1;\ 0;\ 0)$ cũng được $0$, vì $3\cdot0-2\cdot(-1)+1\cdot(-2)=0$, với $(0;\ 1;\ 0)$ cũng thế, vì $3\cdot1-2\cdot0+1\cdot(-3)=0$, với $(0;\ 0;\ 1)$ cũng thế nốt, vì $3\cdot2-2\cdot3+1\cdot0=0$. Vậy đo với mũi tên nào cũng được $0$. Nói như chuyện thứ nhất, máy đo này suy biến.

![Hình 3. Điều mà máy đo trong không gian nhìn thấy. Hình được xoay để nắng chiếu dọc theo (3; −2; 1) rọi thẳng xuống một mặt phẳng. Máy chỉ diện tích cái bóng nhân với √14. Mũi tên nằm dọc theo tia nắng thì không có bóng.](figs/03-vi.svg)

Máy này cũng đo diện tích, nhưng là diện tích của một cái bóng. Cho nắng chiếu dọc theo $(3;\ -2;\ 1)$ xuống một mặt phẳng vuông góc với tia nắng. Bóng của một mũi tên là mũi tên ấy cộng với một bội nào đó của $(3;\ -2;\ 1)$, mà cái bội ấy chỉ góp $0$ vào mọi số chỉ. Vậy máy không phân biệt được hai mũi tên với hai cái bóng của chúng. Còn trong mặt phẳng của những cái bóng, máy đo thay phiên nào cũng chỉ diện tích có dấu nhân với một số cố định, như cái máy đầu chuyện với số $1$. Ở đây số ấy là $\sqrt{14}$, độ dài của $(3;\ -2;\ 1)$. Riêng điều cuối này ta tạm công nhận.

"Thế thì lấy số khác," Oliver nói. Cậu điền vào ba chỗ trống $1$, $1$ và $1$, rồi $5$, $0$ và $2$, rồi $7$, $8$ và $9$. Lần nào Alice cũng tìm được một mũi tên bị bỏ rơi. Hay là cậu xui?

## Giày trong tủ

Chẳng phải tại xui, và lý do nằm ngay trong tủ giày nhà bạn. Lấy hai mũi tên đo với nhau không được $0$, rồi chia một mũi tên cho số chỉ ấy. Bây giờ chúng đo với nhau được $1$. Gọi chúng là $\mathbf e$ và $\mathbf f$. Chúng thành một đôi, như chiếc giày trái với chiếc giày phải. Mỗi mũi tên $\mathbf v$ khác bây giờ đều sửa được sao cho nó không còn dính dáng gì đến đôi này:

$$\mathbf v'=\mathbf v-B(\mathbf v,\mathbf f)\,\mathbf e+B(\mathbf v,\mathbf e)\,\mathbf f.$$

Thử lại nhé: $B(\mathbf e,\mathbf v')=B(\mathbf e,\mathbf v)+B(\mathbf v,\mathbf e)=0$, vì $B(\mathbf e,\mathbf e)=0$ và $B(\mathbf e,\mathbf f)=1$. Còn $B(\mathbf f,\mathbf v')=B(\mathbf f,\mathbf v)+B(\mathbf v,\mathbf f)=0$, vì $B(\mathbf f,\mathbf e)=-1$. Ở máy $K$, đôi đầu tiên là $(1;\ 0;\ 0)$ và $(0;\ 1;\ 0)$. Cây thước thứ ba đo với cây thứ nhất được $-2$, với cây thứ hai được $-3$, nên nó trở thành $(0;\ 0;\ 1)+3(1;\ 0;\ 0)-2(0;\ 1;\ 0)=(3;\ -2;\ 1)$. Đây rồi, mũi tên bị bỏ rơi! Trong tủ chỉ còn lại một mình nó, mà còn lại một mình thì chỉ có thể đo với chính mình, và được $0$.

Nếu còn lại nhiều mũi tên hơn thì ta tìm đôi tiếp theo trong số ấy, cứ như vậy đến khi mọi mũi tên còn lại đo với nhau đều được $0$. Với bốn cây thước thì có thể ra như sau.

![Hình 4. Một tấm biển bốn hàng, trước và sau khi xếp đôi. Các cây thước mới là (1; 0; 0; 0) với (0; 1; 0; 0) và (2; −1; 1; 0) với (1/4; −1/2; 0; 1/4).](figs/04-vi.svg)

Vậy máy đo thay phiên nào cũng có một tấm biển gồm những khối nhỏ $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, sau đó toàn số $0$. Hạng chính là số cây thước tìm được bạn, mà đã đi từng đôi thì tổng cộng là số chẵn.

| Số chiều | Hạng có thể là | Ít nhất bị mất |
|---|---|---|
| 1 | 0 | 1 hướng |
| 2 | 0; 2 | không mất gì |
| 3 | 0; 2 | 1 hướng |
| 4 | 0; 2; 4 | không mất gì |
| 5 | 0; 2; 4 | 1 hướng |

Khi số chiều là số lẻ, bao giờ cũng thừa ra một chiếc giày. Vì thế tấm biển ba hàng nào của Oliver cũng bỏ rơi một mũi tên, và định thức của nó luôn bằng $0$.

## Chỉ có đôi mà đếm

Bà thợ lát nền định ghi dấu cộng và dấu trừ vào sổ như với các nền khác. Nhưng ở đây ai là dấu cộng? Cho hai chiếc giày đổi chỗ thì số chỉ $1$ thành $-1$, rồi quay ngược một chiếc lại thì nó về $1$. Cái dấu đổi dễ như trở bàn tay thì không phải là tính chất của máy. Cái còn mãi là số đôi. Ta cũng chưa hề phải lấy căn bậc hai hay so sánh với số $0$, chỉ dùng bốn phép tính. Vậy điều này đúng trên mọi trường: hai máy đo thay phiên cùng hạng, trên hai không gian cùng số chiều, thật ra là một máy nhìn qua hai bộ thước.

Còn những cây thước trực giao đối với máy đo, thứ đã giúp dọn mọi cái nền đối xứng? Ở đây không có, trừ khi máy lúc nào cũng chỉ $0$. Vì cây thước nào đo với chính nó cũng được $0$, nếu đo với nhau cũng được $0$ nữa thì tấm biển toàn số $0$.

![Hình 5. Ba đôi thước cho máy đo trong mặt phẳng. Hình dạng khác nhau, diện tích lần nào cũng là 1, và tấm biển vẫn y nguyên.](figs/05-vi.svg)

Trong mặt phẳng có rất nhiều đôi thước như vậy. Ma trận $P$ đưa từ đôi này sang đôi kia có định thức bằng $1$, vì nó không được làm thay đổi diện tích. Các nhà vật lý gặp máy đo này mỗi khi có vật dao động mà không bị ma sát. Họ vẽ một điểm, đi sang phải là vị trí, đi lên là động lượng, tức là khối lượng nhân vận tốc. Theo thời gian, một mảng nhỏ gồm những điểm như thế thay đổi hình dạng, nhưng diện tích của nó giữ nguyên.

## Con đường đã đi

![Hình 6. Từ cái kim không chịu nhúc nhích đến những đôi thước.](figs/06-vi.svg)

Oliver gỡ cả hai mẩu giấy xuống và viết một mẩu mới: "Cần hai mũi tên." Rồi cậu chơi cờ với Alice, và lại về nhì.

Dưới gầm máy đo có phiếu giao hàng của cái nền kế tiếp. Trong đơn có bốn con số, hai trong số đó là $i$ và $-i$, những số mà bình phương bằng $-1$. Quay một mũi tên bằng $i$ hai lần thì nó chỉ ngược lại đằng sau. Bà thợ nhìn cuốn sổ chia hai cột, một cột cộng, một cột trừ. Vậy thì $i$ phải ghi vào cột nào?

## Bí mật toán học

> **Dạng thay phiên:** dạng song tuyến tính $B$ trên $V$ có $B(\mathbf v,\mathbf v)=0$ với mọi $\mathbf v$ thuộc $V$. Khi đó $B(\mathbf v,\mathbf u)=-B(\mathbf u,\mathbf v)$. Nếu trên trường ấy $1+1\neq0$ thì chiều ngược lại cũng đúng.
>
> **Cơ sở symplectic:** cho $V$ có số chiều hữu hạn trên một trường bất kỳ. Với mọi dạng thay phiên $B$, tồn tại một cơ sở $\mathbf e_1,\dots,\mathbf e_m,\mathbf f_1,\dots,\mathbf f_m,\mathbf z_1,\dots,\mathbf z_r$ có $B(\mathbf e_k,\mathbf f_k)=1=-B(\mathbf f_k,\mathbf e_k)$, còn với mọi cặp vector cơ sở khác thì $B=0$.
>
> **Hạng chẵn:** hạng của dạng thay phiên bằng $2m$. Hai dạng thay phiên trên $V$ tương đương khi và chỉ khi có cùng hạng.

Các vector $\mathbf z_1,\dots,\mathbf z_r$ là những chiếc giày lẻ. Chúng sinh ra không gian gồm mọi vector đo với vector nào cũng được $0$. Nếu $r=0$ thì dạng ấy gọi là dạng symplectic, và chuyện này chỉ có thể xảy ra khi số chiều là số chẵn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Thay phiên | Hai chân cùng một hướng: $0$ | So hai mũi tên, không đo một mũi tên |
| Dấu | Rẽ trái hay rẽ phải | Phân biệt hai mặt của một diện tích |
| Diện tích có dấu | $u_1v_2-u_2v_1$ | Thửa ruộng bao nhiêu góc cũng tính được |
| Từng đôi | Giày trong tủ | Hiểu vì sao hạng là số chẵn |
| Số chiều lẻ | Thừa một chiếc giày | Biết rằng có một hướng bị mất |

## Thử nghĩ xem

1. Trên máy đo của mặt phẳng, $(2;\ 5)$ đo với $(4;\ 1)$ được số nào? Tam giác nào có diện tích bằng nửa diện tích ấy?
2. Máy đo $u_1v_3-u_3v_1+2u_2v_3-2u_3v_2$ nhận các mũi tên trong không gian. Hãy tìm một đôi thước và mũi tên bị bỏ rơi.
3. Có người khoe một dạng thay phiên hạng $3$ trên không gian $4$ chiều. Bạn trả lời người ấy thế nào?

::: {.answers}
**Lời giải.** 1. $2\cdot1-5\cdot4=-18$. Tam giác có ba đỉnh $(0;\ 0)$, $(2;\ 5)$, $(4;\ 1)$ có diện tích $9$. 2. $(1;\ 0;\ 0)$ đo với $(0;\ 0;\ 1)$ được $1$. Cây thước thứ hai $(0;\ 1;\ 0)$ đo với cây thứ nhất được $0$, với cây thứ ba được $2$, nên nó trở thành $(0;\ 1;\ 0)-2(1;\ 0;\ 0)=(-2;\ 1;\ 0)$. Mũi tên này đo với mũi tên nào cũng được $0$. 3. Nhờ người ấy xem lại. Những cây thước tìm được bạn đi thành từng đôi, nên hạng chỉ có thể là $0$, $2$ hoặc $4$.
:::

## Ghi chú lịch sử

**Cái tên gây phiền.** Những phép đổi thước giữ nguyên một máy đo như thế từ lâu được Hermann Weyl gọi là "complex group". Chữ "complex" ở đây chỉ các phức hợp đường thẳng, tức là một họ đường thẳng trong không gian, chẳng liên quan gì đến số phức, vốn cũng gọi là "complex". Trong cuốn *The Classical Groups* năm 1939, ông viết rằng cái tên ấy càng ngày càng làm ông khó xử, vì nó đụng với chữ dùng cho số phức. Ông bèn thay chữ gốc Latin bằng chữ Hy Lạp tương ứng, và thế là có từ "symplectic". Trước nữa, nhóm này từng mang tên "Abelian linear group" để vinh danh Abel, người đầu tiên nghiên cứu nó.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", MacTutor.*

**Một người trọ nổi tiếng.** Năm 1798 Gauss đến Helmstedt, nghe Johann Friedrich Pfaff giảng bài và còn ở trọ ngay trong nhà ông. Công trình quan trọng nhất của Pfaff ra đời năm 1815, khi ông đã gần năm mươi tuổi. Nó viết về phương trình vi phân, và các dạng trong đó mang tên ông. Gauss viết bài khen, nhưng phải đến năm 1827, khi Jacobi viết về nó, người ta mới thấy hết giá trị. Có một con số tính từ các tấm biển của ta cũng mang tên Pfaff, gọi là Pfaffian. Với tấm biển bốn hàng ở Hình 4, nó bằng $1\cdot1-1\cdot1+2\cdot2=4$, và bình phương của nó, $16$, chính là định thức.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Johann Friedrich Pfaff", MacTutor.*

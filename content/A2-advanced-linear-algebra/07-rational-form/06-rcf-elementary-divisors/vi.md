---
title: Cầu thang trở lại
form: 2
quote: "Tóc tôi tự cắt lấy. Lần nào cũng có một bên dài hơn, thế là tôi cắt bên kia, rồi dần dần tôi chuyển sang đội mũ."
by: "Một quý ông không chịu bỏ mũ ra"
---

Cây kéo treo trên tường kho khuôn dài bằng cánh tay Oliver và còn nhiều tuổi hơn bà thợ khuôn. Kéo này cắt biển đồng thành những tấm nhỏ hơn, tờ giấy dán bên cạnh ghi thế, nhưng chỉ cắt ở chỗ cắt được. Oliver đặt một tấm biển vào giữa hai lưỡi kéo rồi tì người lên cán. Cậu đu lên cán. Cậu cởi cả hai chiếc giày rồi đứng hẳn lên. Kéo không nhúc nhích, còn Oliver thì tụt xuống ở phía bên kia. Trên tấm biển không có lấy một vết xước.

Hôm trước, Số Tám vừa có một ngăn kéo, trong đó là một khối cỡ 7. Từ Chương 6 ta đã biết máy này có một cầu thang ba nấc. Nếu cây kéo lấy ra được cầu thang ấy thì phải đặt lưỡi vào đâu, và vì sao có tấm biển kéo không chịu cắt?

## Một tấm cắt được

Alice tìm một tấm hợp ý cây kéo. Cô lấy ma trận đồng hành của $x^2-5x+6$, có hai hàng $0,-6$ và $1,5$. Xoẹt một cái, trên bàn có hai tấm nhỏ. Tấm này ghi số $2$, tấm kia ghi số $3$.

Đa thức ấy là một tích, $x^2-5x+6=(x-2)(x-3)$. Nhưng lưỡi kéo đâu có cắt đa thức. Kéo cắt một cỗ máy, và lý do phải nằm trong cỗ máy. Ở mục 7.2, đó là cỗ máy nhân đôi mặt số thứ nhất, nhân ba mặt số thứ hai, còn khối kia là căn phòng của cú gõ $v=(1,1)$. Alice bèn thử áp từng thừa số vào cú gõ này:

| Công thức | Áp vào $(1,1)$ | Phần còn lại |
|---|---|---|
| $x-3$ | $(2,3)-3\,(1,1)=(-1,0)$ | Phần được nhân đôi |
| $x-2$ | $(2,3)-2\,(1,1)=(0,1)$ | Phần được nhân ba |

Mỗi thừa số dọn mất một phần và để lại phần kia. Mà chẳng rơi rớt gì cả, vì hiệu của hai công thức là $(x-2)-(x-3)=1$. Hiệu của hai phần vì thế là cả cú gõ: $(0,1)-(-1,0)=(0,1)+(1,0)=(1,1)$. Cú gõ tách thành hai cú gõ, căn phòng tách thành hai căn phòng, một cho $x-2$ và một cho $x-3$.

![Hình 1. Cú gõ (1, 1) là tổng của một phần chỉ nhân đôi và một phần chỉ nhân ba.](figs/01-vi.svg)

Cứ khi nào đa thức là tích của hai phần không có ước chung thì làm được như vậy. Khi ấy, từ các bội của hai phần ta ghép ra được số $1$, giống như với số nguyên. Với $x-2$ và $x-3$, lấy hiệu là có ngay. Với $x-1$ và $x-4$, hiệu là $3$, chia cho $3$ là xong. Với $x^2+1$ và $x$ thì nhân với số thôi chưa đủ, nhưng ta được nhân với cả đa thức: $1\cdot(x^2+1)-x\cdot x=1$.

Số $1$ ấy làm được hai việc. Một là lắp hai phần của cú gõ lại với nhau, nên hai căn phòng gộp lại thì đủ cả căn phòng lớn. Hai là cho biết hai phòng chung nhau những gì. Mũi tên nằm trong cả hai phòng thì công thức nào cũng làm rỗng được, nên số $1$ ghép từ hai công thức cũng làm rỗng được. Mà $1$ thì giữ nguyên mọi thứ, vậy mũi tên ấy chính là $\mathbf 0$. Hai phòng không chung nhau gì khác, và nhát cắt gọn gàng.

## Một tấm không chịu cắt

Thế Oliver đã cố cắt tấm nào? Tấm của cậu có đa thức $x^2-4x+4$. Cũng là tích mà, cậu cãi, $x-2$ nhân $x-2$. Hai phần thì một nhát kéo.

Nhưng từ $x-2$ và $x-2$ thì không ghép ra được số $1$. Cộng trừ kiểu gì, ước chung vẫn còn đó. Hỏi cỗ máy thì cũng được câu trả lời ấy. Giả sử cắt được tấm biển thành hai tấm, mỗi tấm một con số. Cả hai con số đều phải là $2$, vì đa thức không có nghiệm nào khác. Khi đó cả hai mặt số đều nhân đôi, và chỉ cần $x-2$ là làm rỗng mọi gói hàng. Vậy mà công thức ngắn nhất của máy này lại là $(x-2)^2$. Lỗi không ở cây kéo, cũng không ở cân nặng của Oliver.

Với lũy thừa cao hơn cũng vậy. Giả sử cắt được khối có công thức $(x-2)^3$. Mỗi phần sẽ có ít hơn ba mặt số, và chỉ cần $(x-2)^2$ là làm rỗng cả hai. Vậy mà công thức ngắn nhất của khối lại là $(x-2)^3$.

Có gì trong tấm biển giữ hai mặt số dính vào nhau? Lấy cú gõ $v$ và mũi tên $u=(x-2)\,v$, tức là chạy một nhịp rồi trừ đi hai bản. Sau một nhịp, $v$ thành $2v+u$, còn $u$ thành $2u$, vì áp $x-2$ thêm lần nữa thì ra $\mathbf 0$. Đọc trên hai mặt số $u$, $v$, tấm biển có hai hàng $2,1$ và $0,2$. Đó là cầu thang hai nấc của Chương 6. Các nấc thang bám vào nhau, lưỡi kéo không lách vào giữa được.

![Hình 2. Hai khối đặt dưới lưỡi kéo. Bên trái, hai mũi tên chẳng dính dáng gì nhau. Bên phải, cứ mỗi nhịp v lại chuyền cho u một phần.](figs/02-vi.svg)

::: {.verse}
**Cây kéo khó tính**

| Hai và hai, cắt làm đôi
| Cậu đu lên cán, kéo ngồi trơ trơ
| Hai và ba, kéo chẳng chờ
| Nghe vang tiếng xoẹt, hai tờ rời ra
|
| Còn nhau một ước chung mà
| Kéo đành khép lưỡi, về nhà ngồi chơi
:::

## Cắt đến khi hết cắt

Vậy là mỗi khối được cắt ở chỗ hai thừa số không có ước chung. Cắt mãi thì mỗi mảnh ứng với lũy thừa của một đa thức duy nhất, loại không phân tích thêm được nữa. Các lũy thừa ấy được gọi là các **ước sơ cấp** của cỗ máy, mỗi mảnh một ước.

Số Tám là cỗ máy tám mặt số ở đáy Xưởng Tối. Nhãn của máy ở mục 7.5 ghi $x$ và $m=x^3(x^2+1)(x^2+x+1)$. Khối thứ nhất bé quá, chẳng còn gì để cắt. Ở khối thứ hai, ba thừa số đôi một không có ước chung. Hai nhát kéo, và trên bàn có bốn mảnh:

$$x,\qquad x^3,\qquad x^2+1,\qquad x^2+x+1$$

![Hình 3. Số Tám trước và sau khi cắt. Khối cỡ 7 tách thành ba mảnh cỡ 3, 2 và 2.](figs/03-vi.svg)

Cầu thang đây rồi. Mảnh $x^3$ có cỡ 3, và công thức của mảnh cho biết ba nhịp thì rỗng, hai nhịp thì chưa. Đó chính là cầu thang ba nấc cho số $0$. Mảnh $x$ là cái nấc lẻ. Cầu thang vẫn nằm trong khối cỡ 7 từ đầu đến giờ, có điều các mặt số của khối ấy trộn lẫn cả ba mảnh.

Nói chung thì cũng thế. Mảnh có công thức $(x-\lambda)^k$ là một cầu thang $k$ nấc cho số $\lambda$, và muốn tìm các nấc thì làm như trên: lấy một cú gõ rồi áp $x-\lambda$ hết lần này đến lần khác. Nếu mảnh nào cũng có dạng ấy thì ta gặp lại dạng Jordan của Chương 6, bằng một con đường khác.

## Đường về

Sáu giờ chiều, bà thợ khuôn muốn kệ của mình gọn gàng trở lại, nên bốn mảnh phải ghép thành khối. Oliver ghép $x$ với $x^2+1$ và $x^2+x+1$, còn $x^3$ thì để riêng một khối. Máy chạy, và đúng là Số Tám. Nhưng nếu ghi lên nhãn thì được hai đa thức bậc $5$ và bậc $3$, chẳng cái nào là ước của cái nào. Danh sách như thế không có ngăn kéo nào nhận.

Phải ghép sao cho đa thức trước là ước của đa thức sau? Khối cuối phải là bội của mọi khối khác. Vậy mỗi loại mảnh góp vào đó mảnh lớn nhất. Khối ngay trước lấy mảnh lớn thứ hai của mỗi loại, nếu có, rồi cứ thế lùi dần. Bà thợ khuôn có sẵn một cái khay cho việc này, mỗi loại một hàng.

| Loại | Khối cuối | Khối trước đó |
|---|---|---|
| $x$ | $x^3$ | $x$ |
| $x^2+1$ | $x^2+1$ | |
| $x^2+x+1$ | $x^2+x+1$ | |
| Tích | $m$ | $x$ |

Hai mảnh cùng loại thì không bao giờ vào chung một khối. Khối ứng với $x^3\cdot x=x^4$ phải bốn nhịp mới rỗng. Còn $x^3$ và $x$ đứng cạnh nhau thì ba nhịp đã rỗng.

Thử lại với một máy năm mặt số có các mảnh $(x-2)^2$, $x-2$, $x-3$, $x-3$. Khối cuối nhận $(x-2)^2$ và $x-3$, khối trước đó nhận $x-2$ và $x-3$. Nhãn là $(x-2)(x-3),\ \ (x-2)^2(x-3)$, bậc của hai đa thức cộng lại là $2+3=5$. Có nhãn thì ra các mảnh, có các mảnh thì ra nhãn. Cho nên danh sách các mảnh cũng nói đúng được đó là cỗ máy nào.

![Hình 4. Cái khay. Mỗi loại một hàng, mảnh lớn nhất nằm bên phải, mỗi cột là một khối.](figs/04-vi.svg)

## Xem máy chạy

Nhãn đã nói đủ rồi thì cần các mảnh làm gì? Nhìn khối cỡ 7, ta không thấy được máy làm gì. Nhìn các mảnh thì thấy, vì mảnh nào chạy riêng mảnh ấy.

| Mảnh | Việc của mảnh | Số nhịp |
|---|---|---|
| $x$ | Mất ngay | 1 |
| $x^3$ | Mỗi nhịp mọi thứ tụt một nấc, rồi hết | 3 |
| $x^2+1$ | Xoay một phần tư vòng, hết vòng lại về chỗ cũ | 4 |
| $x^2+x+1$ | Chạy vòng quanh ba chỗ | 3 |

Vì $x^2+1$ là ước của $x^4-1$, nên sau bốn nhịp mọi thứ y như cũ. Tương tự, $x^2+x+1$ là ước của $x^3-1$. Bốn và ba gặp nhau lần đầu ở $12$. Chẳng phải tính gì thêm, Alice nói được Số Tám làm gì với mọi cú gõ: sau ba nhịp các cầu thang trống trơn, và từ đó trở đi cứ $12$ nhịp là mọi thứ lặp lại. Cô xuống tận nơi lắng nghe. Oliver đếm to từng nhịp, đến $12$ thì mặt mày hãnh diện như thể chính cậu vừa quay máy.

![Hình 5. Bốn mảnh theo từng nhịp. Ô đậm là y như lúc đầu, ô nhạt là đang chạy dở, ô trắng là rỗng. Sau mười hai nhịp, hai vòng quay cùng về chỗ cũ.](figs/05-vi.svg)

## Cắt được hay không còn tùy số nào được dùng

Mấy chữ "không phân tích thêm được nữa" có một cái bẫy. Trong các số thực, $x^2+1$ không phân tích được, vì chẳng số thực nào bình phương lên bằng $-1$. Nhưng ai có số $i$ trong túi thì viết $x^2+1=(x-i)(x+i)$, và kéo cắt ngọt. Cũng vậy, $x^2+x+1$ có hai nghiệm phức là $\omega$ và $\bar\omega$. Trên $\mathbb C$, Số Tám có sáu mảnh, mảnh nào cũng là cầu thang, trong đó năm cầu thang chỉ có một nấc.

Tấm nhãn thì khác. Nhãn có được nhờ dọn dẹp bằng bốn món đồ nghề, không phải phân tích gì. Vậy các mảnh phụ thuộc vào những số ta cho phép dùng. Còn nhãn thì có phụ thuộc không?

![Hình 6. Cùng một cỗ máy. Chỉ dùng số thực thì được bốn mảnh, dùng cả số phức thì được sáu.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ khối tới các mảnh rồi quay về.](figs/07-vi.svg)

::: {.verse}
**Mười hai nhịp**

| Cầu thang ba nhịp trống không
| Hai đôi mặt số vẫn vòng quanh thôi
| Bên này bốn nhịp đủ rồi
| Bên kia ba nhịp lại ngồi chỗ xưa
|
| Mười hai nhịp, gặp lại chưa?
| Cả hai đúng chỗ như vừa gõ xong
:::

Bà thợ khuôn treo cây kéo trở lại lên tường, cao hơn lúc trước một chút. Alice thì vẫn nghĩ về số $i$. Ở nước ngoài, tức là xứ của số phức, người ta cắt được thứ mà ở nhà phải để nguyên. Ở đó chìa khóa cũng nhiều hơn, vì răng chìa có thể chỉnh thành $i$. Có khi nào hai tấm biển ra nước ngoài thì là một máy, về nhà lại là hai không?

## Bí mật toán học

> Cho $A$ là ma trận vuông trên trường $F$, có các nhân tử bất biến $d_1,\dots,d_s$.
>
> 1. **Cắt.** Nếu $p=q\,r$ và $q$, $r$ không có ước chung thì $C(p)$ đồng dạng với ma trận chéo khối gồm $C(q)$ và $C(r)$. Nếu $q$ bất khả quy thì $C(q^k)$ không cắt được thành các khối nhỏ hơn.
> 2. **Ước sơ cấp.** Viết mỗi $d_i$ thành tích các lũy thừa $q^k$ của những đa thức bất khả quy khác nhau có hệ số cao nhất bằng $1$. Danh sách mọi lũy thừa ấy, lấy với mọi $i$, là danh sách các ước sơ cấp. Hai ma trận đồng dạng trên $F$ khi và chỉ khi chúng có cùng danh sách này.
> 3. **Đường về.** Tích các lũy thừa cao nhất của mỗi $q$ là $d_s$, tích các lũy thừa cao thứ hai là $d_{s-1}$, và cứ thế tiếp tục.
> 4. **Cầu thang.** $C\big((x-\lambda)^k\big)$ đồng dạng với khối Jordan cấp $k$ của $\lambda$. Nếu trên $F$ đa thức $\chi_A$ là tích các nhân tử $x-\lambda$ thì các ước sơ cấp cho ta dạng Jordan.
>
> **Lý do của 1.** Khi không có ước chung, có các đa thức $a$, $b$ để $a\,q+b\,r=1$. Vậy $v=a(A)q(A)\,v+b(A)r(A)\,v$. Phần thứ nhất bị $r$ làm rỗng, phần thứ hai bị $q$ làm rỗng.

Cách đọc các ký hiệu: đa thức bất khả quy là đa thức không viết được thành tích của hai đa thức bậc thấp hơn trên $F$. $C(p)$ là ma trận đồng hành của $p$, còn $\chi_A$ là đa thức đặc trưng. Trong ví dụ nhỏ của ta, $q=x-2$, $r=x-3$, $a=1$ và $b=-1$. Lũy thừa nào có mặt ở hai đa thức $d_i$ thì được ghi hai lần trong danh sách.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cắt được | $(x-2)-(x-3)=1$ | Tách một cú gõ mà không rơi rớt gì |
| Không cắt được | Oliver đu trên cán kéo | $(x-2)^2$ là cầu thang, phải để nguyên |
| Ước sơ cấp | Bốn mảnh trên bàn | Nghe ra cỗ máy làm gì |
| Đường về | Cái khay, mảnh lớn nhất vào khối cuối | Từ các mảnh ra tấm nhãn |
| Trên trường nào | Số $i$ trong túi | Nói rõ đang cắt với những số nào |

## Thử nghĩ xem

1. Một máy có các mảnh $(x-1)^2$, $x-1$, $x-1$ và $x+2$. Máy có bao nhiêu mặt số, trên nhãn ghi gì?
2. Nhãn của một máy chỉ ghi $x^4-1$. Trên số thực, máy có những mảnh nào? Sau bốn nhịp thì sao?
3. Vì sao trên số thực không danh sách nào có mảnh $x^2-1$?

::: {.answers}
**Lời giải.** 1. $2+1+1+1=5$ mặt số. Khối cuối nhận $(x-1)^2$ và $x+2$, còn lại hai lần $x-1$. Nhãn là $x-1,\ x-1,\ (x-1)^2(x+2)$. 2. $x^4-1=(x-1)(x+1)(x^2+1)$, vậy có ba mảnh ứng với ba đa thức này. Sau bốn nhịp mọi thứ y như cũ. 3. $x^2-1=(x-1)(x+1)$, hai thừa số không có ước chung, nên kéo còn cắt tiếp được.
:::

## Ghi chú lịch sử

**Cái tên do một thầy dạy thể dục đặt.** Karl Weierstrass dạy học nhiều năm ở hai trường trung học nước Phổ. Ngoài toán, ông phải dạy cả vật lý, thực vật học, địa lý, lịch sử, tiếng Đức, tập viết và cả thể dục. Về sau ông nhắc tới quãng thời gian ấy là "ảm đạm, buồn chán triền miên". Theo cuốn sách của Maxime Bôcher, ông là người đầu tiên dùng thuật ngữ ước sơ cấp, bằng tiếng Đức. Trong tiếng Anh, người ta gặp nó vào tháng 4 năm 1893, trong một bài của J. W. A. Young về lý thuyết nhóm.

*Nguồn: MacTutor History of Mathematics, "Karl Weierstrass", và J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (E)".*

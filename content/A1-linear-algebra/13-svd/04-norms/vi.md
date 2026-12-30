---
title: Chỉ đủ chỗ cho một con số
form: 2
quote: "Giải nhất trao cho cả hai cỗ máy, vì máy nào cũng mạnh hơn máy kia."
by: "Báo làng Mái Đỏ, trang ba"
---

Hội chợ làng năm nào cũng có giải cho củ cải dài nhất và luống cày thẳng nhất. Năm nay có hai bác nông dân đòi thêm một giải nữa, cho cỗ máy mạnh nhất.

Hai bác đứng hai bên một chiếc bàn gỗ, không ai nhìn ai. Bác nông dân mang đến cỗ máy đã nuốt chiếc ô. Bác hàng xóm thì đánh bóng tấm biển trên máy mình đến mức soi vào cạo râu được. Đứng giữa là cô Eleanor. Ngày trước cô chơi dương cầm ở những phòng hòa nhạc lớn, đến giờ có ai đánh sai một nốt cách hai lần cửa đóng cô vẫn nghe ra. Nay cô làm chủ bút tờ báo của làng Mái Đỏ. Trên trang ba, cô đã chừa một dòng cho cỗ máy thắng giải, đủ chỗ cho một con số.

Cô nhìn tấm biển bên này, nhìn tấm biển bên kia, rồi bật cười. Cả hai đều có một số 3, một số 4 và hai số 0. Máy của bác nông dân ghi $\begin{pmatrix}3&0\\4&0\end{pmatrix}$, máy của bác hàng xóm ghi $\begin{pmatrix}0&3\\4&0\end{pmatrix}$. Hai bác giận nhau cả tuần chỉ vì bốn con số giống hệt nhau.

## Hai cỗ máy, bốn con số giống nhau

Cô bé Alice cho một hình tròn bằng bìa đi qua từng máy. Các cột trên tấm biển cho biết mũi tên $(1;0)$ và mũi tên $(0;1)$ đi đến đâu. Với máy của bác nông dân, đó là $(3;4)$ và $(0;0)$, nên hình tròn thành một cái que, và các giá trị kỳ dị là $5$ và $0$. Với máy của bác hàng xóm, đó là $(0;4)$ và $(3;0)$. Hai mũi tên này vuông góc sẵn rồi, nên chúng chính là hai cánh của chữ thập đi ra, và các giá trị kỳ dị là $4$ và $3$.

![Hình 1. Bốn con số giống nhau, đặt ở những chỗ khác nhau. Một máy cho ra cái que, máy kia cho ra hình elip.](figs/01-vi.svg)

Thi bánh thì phải có ba giám khảo, nên thi máy cũng vậy. Ba giám khảo là Oliver, giáo sư Abel và Alice.

## Ba giám khảo

Oliver thích xem đồ vật bay. Cậu lấy những cái que dài $1$, đút vào máy theo mọi độ nghiêng nghĩ ra được, rồi ghi lại cái dài nhất chui ra. Máy của bác nông dân được $5$, máy của bác hàng xóm được $4$. Đó là giá trị kỳ dị lớn nhất. Con số cho biết một ma trận lớn cỡ nào gọi là **chuẩn**, và chuẩn của Oliver là **chuẩn toán tử**, còn gọi là chuẩn phổ. Ở máy của bác nông dân, không mũi tên nào dài ra quá gấp $5$. Ai đóng cái kệ ở phía sau máy thì biết phải đóng dài bao nhiêu.

Giáo sư Abel không động đến máy. Ông bình phương mọi số trên tấm biển, cộng lại rồi khai căn, giống như khi tính độ dài một mũi tên. Được $\sqrt{9+16}=5$, và tấm biển kia cũng $5$. Đây là **chuẩn Frobenius**. Tính thế này chẳng cần chữ thập, cũng chẳng cần mặt số. Nhưng con số ấy không phải độ dài của thứ gì đi ra cả. Với máy $\begin{pmatrix}3&0\\4&5\end{pmatrix}$, chuẩn này là $\sqrt{50}\approx7{,}07$, trong khi ta đã biết không mũi tên nào dài $1$ mà ra khỏi máy ấy lại dài hơn $6{,}71$.

Alice muốn biết gộp mọi hướng lại thì máy kéo được bao nhiêu, nên cô cộng các giá trị kỳ dị. Được $5+0$ và $4+3$. Tổng này là **chuẩn hạt nhân**. Hai máy có cùng chuẩn Frobenius, nhưng máy thứ nhất dồn hết sức vào một hướng, cộng lại là thấy ngay. Thử bình phương tổng ấy: $(\sigma_1+\sigma_2)^2$ bằng $\sigma_1^2+\sigma_2^2$ cộng thêm $2\sigma_1\sigma_2$. Với bác nông dân là $25+0$, với bác hàng xóm là $25+24=49$. Phần cộng thêm chỉ bằng $0$ khi một trong hai lực kéo bằng $0$. Vì vậy, trong những máy có cùng chuẩn Frobenius, tổng nhỏ nhất thuộc về những máy chỉ có một nhạc công.

| Giám khảo | Đo cái gì | Bác nông dân (5 và 0) | Bác hàng xóm (4 và 3) | Giải thuộc về |
|---|---|---|---|---|
| Oliver | lực kéo lớn nhất | 5 | 4 | bác nông dân |
| Giáo sư Abel | bình phương mọi số trên biển, cộng lại, khai căn | 5 | 5 | cả hai |
| Alice | tổng các giá trị kỳ dị | 5 | 7 | bác hàng xóm |

![Hình 2. Đặt hai giá trị kỳ dị vuông góc với nhau. Oliver lấy cạnh góc vuông dài hơn, giáo sư lấy cạnh huyền, còn Alice đi dọc theo cả hai cạnh góc vuông.](figs/02-vi.svg)

Với cỗ máy nào cũng vậy, số của Oliver nhỏ nhất, số của Alice lớn nhất, số của giáo sư nằm giữa, và có khi chúng bằng nhau. Nhìn hình thì hiểu vì sao. Cạnh huyền không bao giờ ngắn hơn một cạnh góc vuông, cũng không bao giờ dài hơn đường vòng qua cả hai cạnh. Riêng máy của bác nông dân có cạnh thứ hai bằng $0$, nên cả ba số bằng nhau.

Nhưng giáo sư chỉ nhìn tấm biển, sao con số của ông lại dính dáng đến giá trị kỳ dị? Đó là vì phép xoay không làm con số ấy thay đổi. Xoay cả cỗ máy thì các số trên biển khác đi, nhưng mỗi cột là một mũi tên, mà xoay thì mũi tên vẫn dài như cũ. Vậy tổng các bình phương giữ nguyên. Đó là phép xoay cuối. Với phép xoay đầu, hãy lật tấm biển qua đường chéo chính để hàng thành cột. Trên biển vẫn là bốn bình phương ấy, nhưng ba cỗ máy giờ đứng theo thứ tự ngược lại (chương 3), và phép xoay đầu đã thành phép xoay cuối. Vậy phép xoay này cũng không làm tổng thay đổi. Bỏ cả hai phép xoay đi thì chỉ còn máy giữa, mà trên biển máy giữa là hai giá trị kỳ dị. Do đó các bình phương trên tấm biển ban đầu cộng lại đúng bằng $\sigma_1^2+\sigma_2^2$.

![Hình 3. Máy $\begin{pmatrix}3&0\\4&5\end{pmatrix}$ trước và sau khi xoay. Các số khác đi, hai cột vẫn dài 5, và tổng các bình phương vẫn là 50.](figs/03-vi.svg)

::: {.verse}
**Chấm giải**

| Người chờ que phóng ra xa,
| Người bình phương hết, rồi là lấy căn.
| Người kia cộng lại băn khoăn:
| Ba con số ấy, biết rằng ai hơn?
| Hỏi ra mới rõ nguồn cơn:
| Ba câu hỏi khác, chẳng hơn kém gì.
:::

Cô Eleanor có ba kết quả mà chỉ có một dòng báo. "Thế ai đúng?", cô hỏi. Giáo sư bảo còn tùy máy dùng làm gì. Muốn kéo một cái xe, và được đặt xe vào khe theo ý mình, thì chọn máy của bác nông dân rồi đặt xe nằm ngang: ở hướng ấy máy kéo mạnh gấp $5$, còn đặt đứng thì máy nhân với $0$. Muốn hướng nào cũng không mất thì chọn máy kia. Còn muốn so hai bảng số với nhau, từng con số một, thì cách của ông tiện nhất. Hai bác nhẩm lại: mỗi người thắng một lần, còn một lần cả hai cùng thắng. Thế là chẳng ai hơn ai, và họ lại nói chuyện với nhau.

## Quầy đoán mũi tên của Oliver

Cũng ở hội chợ, Oliver mở một quầy trò chơi. Khách đứng sau tấm rèm, lén cho một mũi tên vào máy. Cậu chỉ thấy cái đi ra. Rồi cậu đi theo đường quay về, như trong vụ chiếc ô, và nói khách đã cho vào mũi tên nào. Nói sai thì cậu mất một chiếc bánh gừng.

Máy của cậu có tấm biển $\begin{pmatrix}10&0\\0&0{,}1\end{pmatrix}$. Cô Eleanor cho vào $(1;0)$, và $(10;0)$ đi ra. Nhưng vạch nhỏ nhất trên thước của Oliver là $0{,}01$. Cậu đọc lệch một vạch, thành ra được $(10;0{,}01)$. Lệch $0{,}01$ so với độ dài $10$ là lệch một phần nghìn. Cậu chia số thứ nhất cho $10$, chia số thứ hai cho $0{,}1$, rồi dõng dạc tuyên bố $(1;0{,}1)$. Bây giờ độ lệch là $0{,}1$ so với độ dài $1$. Một phần nghìn đã thành một phần mười, và cô Eleanor nhăn mặt như thể vừa có ai ngồi phịch lên phím đàn.

![Hình 4. Lúc đi ra, độ lệch gần như không thấy. Trên đường về, so với mũi tên, độ lệch lớn lên một trăm lần. Trong hình, các độ lệch được vẽ to hơn thật, còn lại đều đúng tỉ lệ.](figs/04-vi.svg)

Oliver không hề tính sai. Mũi tên nằm dọc theo cánh mạnh, trên đường về bị chia cho $10$. Độ lệch nằm dọc theo cánh yếu, ở đó đường về chia cho $0{,}1$, tức là phóng to lên mười lần. So với mũi tên, độ lệch đã lớn lên $10/0{,}1=100$ lần.

Con số ấy là **số điều kiện**: giá trị kỳ dị lớn nhất chia cho giá trị kỳ dị nhỏ nhất. Người ta ghi số ấy là $\kappa$, chữ kappa trong tiếng Hy Lạp. Sai số tương đối là sai số đem so với độ dài của chính vật được đo. Trên đường về, sai số tương đối lớn lên nhiều nhất là $\kappa$ lần. Không phải lần nào cũng tệ đến thế. Nếu mũi tên nằm dọc theo cánh yếu còn độ lệch nằm dọc theo cánh mạnh thì sai số tương đối còn nhỏ đi. Nhưng không ai biết trước mình sẽ đo lệch về phía nào.

| Máy giữa | κ | Lệch 1 phần 1000 thành nhiều nhất là | Có thể tin câu trả lời đến đâu |
|---|---|---|---|
| 1 và 1 | 1 | 1 phần 1000 | chính xác như cái thước |
| 4 và 2 | 2 | 2 phần 1000 | gần được như thế |
| 10 và 1 | 10 | 1 phần 100 | hai chữ số đầu là đáng đọc |
| 10 và 0,1 | 100 | 1 phần 10 | chỉ chữ số đầu là đáng đọc |
| 10 và 0,0001 | $100\,000$ | gấp 100 lần chính mũi tên | không tin được gì |

![Hình 5. Bốn cỗ máy đầu tiên trong bảng, vẽ sao cho cánh dài bằng nhau. Elip càng dẹt thì κ càng lớn.](figs/05-vi.svg)

Ai định tính đường về thì nên nhìn $\kappa$ trước. Nếu $\kappa$ là $100$ thì kết quả đo mất đi chừng hai chữ số đáng tin, nếu là $100\,000$ thì mất chừng năm. Tính với nhiều chữ số hơn cũng không cứu được, chỉ có cách đo chính xác hơn.

::: {.verse}
**Nốt lệch, lời cô Eleanor**

| Tôi đánh lệch một nốt,
| Khẽ thôi, chẳng ai hay.
| Đi ngược qua cỗ máy,
| Nốt lệch vang cả ngày.
|
| Bản nhạc về vẫn nhỏ,
| Nốt sai về thật to.
| Thấy hai lực chênh quá,
| Đừng tin vội, hãy đo.
:::

## Số nhỏ thì không đáng sợ

Từ đó Oliver nghi ngờ mọi thứ nhỏ bé. Có một cỗ máy ghi $\begin{pmatrix}0{,}1&0\\0&0{,}1\end{pmatrix}$, làm mọi thứ nhỏ đi mười lần. Định thức chỉ có $0{,}01$, trông như sắp ép bẹp cái gì đó đến nơi. Nhưng máy kéo hai hướng đều như nhau, nên $\kappa=1$. Trên đường về, mũi tên dài ra mười lần, độ lệch cũng dài ra mười lần, nên tỉ số giữa chúng vẫn như cũ.

Ngược lại, máy ở quầy đoán có định thức $10\cdot0{,}1=1$, trông rất yên tâm. Định thức chỉ cho biết diện tích thay đổi ra sao, và ở đó một lực kéo lớn có thể che mất một lực kéo nhỏ. Bảng số chia một trăm con số cho mười có định thức với $99$ chữ số $0$ đứng sau dấu phẩy rồi mới đến chữ số $1$, thế mà vẫn vô hại.

![Hình 6. Định thức nhỏ mà κ = 1, định thức bằng 1 mà κ = 100. Cỗ máy thứ hai mới đáng ngại.](figs/06-vi.svg)

Còn một cách nữa để thấy mối nguy. Ở máy trong quầy đoán, chỉ cần đổi số $0{,}1$ đi $0{,}1$ là tấm biển thành $\begin{pmatrix}10&0\\0&0\end{pmatrix}$, một cỗ máy ép bẹp mọi thứ. So với lực kéo $10$, đó chỉ là thay đổi một phần trăm, và một phần trăm chính là $1/\kappa$.

## Con đường đã đi

![Hình 7. Năm con số có thể hỏi ở một cỗ máy, và mỗi con số trả lời câu hỏi nào.](figs/07-vi.svg)

Cô Eleanor chừa thêm chỗ trên trang ba để in cả bảng của ba giám khảo, câu hỏi in trước, con số in sau. Hai bác chia đôi giải thưởng. Rồi bác nông dân đẩy máy của mình sang quầy Oliver. Ở máy này phải lấy $5$ chia cho $0$, chẳng ra số nào cả. Các nhà toán học ghi $\kappa=\infty$.

Nhưng rèm đã kéo, đã có người cho một mũi tên vào, và $(3;4)$ vừa đi ra. Lúc vào có thể là $(1;0)$, có thể là $(1;3)$, có thể là một chiếc ô. Oliver nhìn chiếc bánh gừng cuối cùng. Nếu giá trị kỳ dị nhỏ nhất bằng $0$ thì người đoán thật thà phải trả lời sao đây?

## Bí mật toán học

> Cho $A$ có các giá trị kỳ dị $\sigma_1\ge\sigma_2\ge\dots\ge\sigma_p\ge0$.
>
> **Chuẩn toán tử:** $\lVert A\rVert=\sigma_1$, và $\lVert A\mathbf x\rVert\le\lVert A\rVert\,\lVert\mathbf x\rVert$ với mọi $\mathbf x$.
>
> **Chuẩn Frobenius:** $\lVert A\rVert_F$ là căn của tổng bình phương mọi phần tử, và cũng bằng $\sqrt{\sigma_1^2+\dots+\sigma_p^2}$.
>
> **Chuẩn hạt nhân:** $\lVert A\rVert_*=\sigma_1+\dots+\sigma_p$.
>
> Phép xoay không làm thay đổi các số này, và $\lVert A\rVert\le\lVert A\rVert_F\le\lVert A\rVert_*$.
>
> **Số điều kiện:** nếu $A$ là ma trận vuông và $\sigma_n>0$ thì $\kappa(A)=\dfrac{\sigma_1}{\sigma_n}\ge1$. Nếu $A\mathbf x=\mathbf b$ và $A\hat{\mathbf x}=\hat{\mathbf b}$, với $\mathbf b\ne\mathbf 0$, thì
>
> $$\dfrac{\lVert\hat{\mathbf x}-\mathbf x\rVert}{\lVert\mathbf x\rVert}\le\kappa(A)\,\dfrac{\lVert\hat{\mathbf b}-\mathbf b\rVert}{\lVert\mathbf b\rVert}$$
>
> **Khoảng cách đến chỗ hỏng:** nếu $A$ là ma trận vuông thì ma trận ép bẹp gần nhất cách $A$ đúng $\sigma_n$, nghĩa là hiệu của hai ma trận có chuẩn toán tử bằng $\sigma_n$.

Hai vạch đứng là ký hiệu của độ dài hay độ lớn, chữ nhỏ ghi phía sau cho biết giám khảo nào đã đo. Dấu mũ chỉ những gì có dính sai số: $\hat{\mathbf b}$ là số đo có lệch, còn $\hat{\mathbf x}$ là kết quả tính từ số ấy. Chữ $p$ là số nhỏ hơn trong hai số: số hàng và số cột.

Để hiểu điều cuối cùng, hãy lấy máy của bác hàng xóm với hai lực kéo $4$ và $3$. Thay đổi $3$ thì lực kéo nhỏ thành $0$, và máy ép bẹp mọi thứ. Thay đổi ít hơn thì không được. Thay đổi tấm biển tức là cộng thêm vào đó một bảng số khác. Nếu bảng cộng thêm có chuẩn toán tử nhỏ hơn $3$ thì đầu mút của mỗi mũi tên dài $1$ chỉ xê dịch một đoạn ngắn hơn $3$. Mà máy kéo mọi mũi tên ấy thành ít nhất là $3$, nên không mũi tên nào về đến $0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chuẩn toán tử | Cái que dài nhất bay ra | Cam đoan đồ vật dài ra nhiều nhất bao nhiêu |
| Chuẩn Frobenius | Cạnh huyền của tam giác | So hai bảng số theo từng con số |
| Chuẩn hạt nhân | Đường đi dọc theo cả hai cạnh góc vuông | Xem sức kéo dồn vào một hướng hay chia ra nhiều hướng |
| Phép xoay | Hai cột vẫn dài 5 | Biết rằng chuẩn thuộc về cỗ máy, không thuộc về cách đặt giấy |
| Số điều kiện | Bản nhạc vẫn nhỏ, nốt lệch vang to | Biết sai số tương đối lớn lên nhiều nhất bao nhiêu lần |
| Định thức | Diện tích có một cạnh mảnh và một cạnh dài | Không dùng để báo nguy được |
| Giá trị kỳ dị nhỏ nhất | Thay đổi biến tấm biển của Oliver thành $\begin{pmatrix}10&0\\0&0\end{pmatrix}$ | Biết cỗ máy ép bẹp gần nhất còn cách bao xa |

## Thử nghĩ xem

1. Một cỗ máy có chín con số, với các giá trị kỳ dị $6$, $3$ và $2$. Ba giám khảo ghi những số nào, và $\kappa$ bằng bao nhiêu?
2. Thước của Oliver có sai số tương đối $0{,}002$, máy của cậu có $\kappa=50$. Sai số tương đối của câu trả lời lớn nhất là bao nhiêu? Nếu mọi số trên biển đều nhỏ đi mười lần thì sao?
3. Có một cỗ máy chỉ biết xoay. Với máy ấy, chuẩn của Oliver và $\kappa$ bằng bao nhiêu, và vì sao đó là cỗ máy tốt nhất cho quầy đoán?

::: {.answers}
**Lời giải.** 1. Oliver ghi $6$, giáo sư ghi $\sqrt{36+9+4}=7$, Alice ghi $11$. $\kappa=6/2=3$. 2. Nhiều nhất là $50\cdot0{,}002=0{,}1$, tức là một phần mười. Các số nhỏ đi thì cũng vậy, vì cả hai giá trị kỳ dị cùng bị chia cho mười và tỉ số vẫn là $50$. 3. Mọi giá trị kỳ dị đều bằng $1$, nên chuẩn bằng $1$ và $\kappa=1$. Trên đường về, sai số tương đối không lớn lên chút nào.
:::

## Ghi chú lịch sử

**Một tiếng mắng.** Người đặt tên cho số điều kiện là Alan Turing, năm 1948. Trong một bài báo năm ấy, ông nhận xét rằng chữ "ill-conditioned" (điều kiện xấu) đã có người dùng từ trước, đôi khi "chỉ như một tiếng mắng dành cho các ma trận hay phương trình". Nhưng phần nhiều, theo ông, chữ ấy mang nghĩa gần với điều mà ông định nghĩa bằng con số ngay sau đó. Trước kia, ai tính ra kết quả sai thì chỉ biết mắng phương trình.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", chữ C, mục "Condition number", MacTutor, Đại học St Andrews.*

**Một hệ số trên trời.** Máy thu vệ tinh tìm vị trí của mình từ khoảng cách đến vài vệ tinh, và đây cũng là một đường quay về. Năm 1999, Richard Langley giải thích rằng sai số đo bị nhân với một hệ số chỉ phụ thuộc vào chỗ đứng của các vệ tinh. Khi chúng chen nhau trong một khoảng trời nhỏ, hệ số ấy lớn. Ông nêu một nơi hay gặp chuyện này: những con phố nằm giữa các tòa nhà cao. Máy thu có tốt đến mấy thì câu trả lời vẫn có thể kém, vì độ lệch rơi đúng vào cánh yếu.

*Nguồn: R. B. Langley, "Dilution of Precision", GPS World, tháng 5 năm 1999.*

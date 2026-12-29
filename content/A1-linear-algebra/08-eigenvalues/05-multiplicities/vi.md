---
title: Khi nhiều bí mật có cùng một tên
---

::: sofar
**Chuyện đã qua.** Chiếc sà lan đã nổi, cửa cảng đã thông. Oliver đã biết rằng một cỗ máy trở nên đơn giản trên tấm bản đồ gồm những con đường mà nó không làm quay, và bên dưới cậu viết bằng mực: *Cỗ máy nào cũng có một tấm bản đồ như thế.* Cậu đã cược cái chốt của cánh buồm xuất phát vào câu ấy. Giáo sư đẩy một cỗ bài cho nó trượt đi, và không nói vì sao. Bây giờ đã gần một giờ sáng.
:::

Vừa mới thắng xong thì chẳng ai muốn nghe rằng còn một cái tời thứ hai.

Nó đứng ở cuối bến tàu thứ hai, giữa hai cây cột, vừa nhỏ vừa cũ. Cả năm nó chỉ có mỗi một việc là kéo cánh buồm xuất phát lên. Cánh buồm treo dưới một thanh gỗ dài. Một sợi dây buộc vào đầu trái thanh gỗ, một sợi buộc vào đầu phải, và tít trên hai cây cột, cách sàn gỗ hai mươi tư bước, có hai cái móc sắt đợi sẵn hai đầu ấy.

"Bốn giờ thì thuyền cá ra khơi," bà Sorrel nói. "Nếu cánh buồm đã nằm trên móc, họ sẽ báo cho mọi bến cảng dọc bờ biển là chủ nhật này có đua thuyền. Nếu chưa, họ cũng báo y như thế, là không có." Bà đặt cái đèn xuống. "Nhưng hai đầu phải lên bằng nhau. Một đầu mà cao hơn chừng một bàn tay thì móc trượt khỏi thanh gỗ, và cả đống rơi xuống đầu bà cháu mình."

"Thế cái tời bị sao ạ?" Oliver hỏi.

"Trước thì chẳng sao cả. Nó là cái tời tốt nhất cảng. Mỗi vòng, trống nào đang có bao nhiêu dây thì cuốn thêm bấy nhiêu. Cứ quấn tay sáu bước bên trái, sáu bước bên phải, rồi quay hai vòng. Sáu, mười hai, hai mươi tư." Bà xoay đèn về phía trống trái. Ở đó treo một cái bánh xe nhỏ chẳng có việc gì mà ở đó. "Giờ trống trái cũng vẫn gấp đôi, nhưng nó còn lấy thêm đúng bằng số dây ở bên *phải*."

![Hình 1. Cái tời thứ hai. Trống trái vướng phải một cái bánh xe của trống phải, nên đầu trái của thanh gỗ lên quá nhanh.](figs/1-sail.svg)

Họ thử với mỗi trống một bước dây, và quay thật chậm.

| Vòng | Trái | Phải |
| --- | --- | --- |
| 0 | 1 | 1 |
| 1 | 3 | 2 |
| 2 | 8 | 4 |
| 3 | 20 | 8 |
| 4 | 48 | 16 |

Cánh buồm treo như lá cờ trên cây cột gãy. Bà Sorrel nói một từ không có trong quyển sách này.

## Một con số gọi hai lần

Oliver xoa tay. Cậu mệt, nhưng giờ cậu đã biết đường, và cậu thích đi trên con đường mà mình biết.

"Mình hỏi xem nó có những con số nào," cậu nói, rồi viết.

$$A=\begin{pmatrix}2&1\\0&2\end{pmatrix}\qquad\det(A-\lambda I)=(2-\lambda)(2-\lambda)$$

"Hai," cậu nói. "Rồi lại hai."

"Thế có tốt không?" bà Sorrel hỏi.

"Không thể tốt hơn được ạ! Cái trục của bà Nell nói số 1 đến hai lần, và trong ngăn kéo là cả một bức tường. Cái tời này nói số 2 hai lần. Vậy trong ngăn kéo này cũng có một bức tường, mà ở chỗ phẳng thì bức tường là tất cả mọi thứ. Đường nào cũng là phố. Mình muốn dùng bản đồ nào cũng được." Cậu nhìn Alice và cố không mỉm cười. "Anh mở nhé?"

"Anh mở đi," Alice nói.

Cậu lấy 2 ra khỏi đường dốc.

$$A-2I=\begin{pmatrix}0&1\\0&0\end{pmatrix}\qquad\text{vậy}\qquad y=0$$

Cậu nhìn nó một lúc. Rồi cậu viết lại lần nữa ở bên dưới, nắn nót hơn, như thể tại chữ xấu.

"Một câu hỏi," Alice nói khẽ. "Mà có hai lựa chọn. Còn lại một."

Trong ngăn kéo có một con đường. Đó là con đường của trống phải trống không. Nếu bên phải không có dây thì trống trái chẳng có gì để lấy thêm, và nó chỉ gấp đôi. Mọi con đường khác đều bị bẻ cong về phía con đường ấy.

"Nhưng phương trình nói *hai lần* cơ mà," Oliver nói.

"Cái tời trước trận bão cũng nói hai lần," giáo sư nói. "Cháu thử tính xem."

Oliver tính. Trước trận bão, chỗ bây giờ là số một thì khi ấy là số không. Phương trình vẫn thế, giống đến từng dấu. Với cái tời kia, con đường nào cũng là đường riêng của nó, còn với cái tời này thì chỉ còn đúng một. Vậy mà phương trình chẳng nhận ra điều gì khác cả.

![Hình 2. Cùng một con số, gọi hai lần. Mỗi mũi tên cho biết đầu của một cặp dây bị kéo về đâu. Trước trận bão, mũi tên nào cũng giữ được đường của mình. Sau trận bão, chỉ còn hai mũi tên nằm ngang.](figs/2-before-after.svg)

## Một dải vải buồm

"Anh chưa thua đâu," Oliver nói.

Cậu đi quanh cái tời một vòng, rồi một vòng nữa. Sau đó cậu lấy trong thùng ra một dải vải buồm cũ, quấn quanh cái bánh xe bên phải, cho bánh xe dày thêm một chút.

"Bây giờ trống phải cuốn thêm nhiều hơn số nó có một tí. Không phải gấp hai mà gấp 2,1. Vậy hai con số là 2 và 2,1, và chúng *khác nhau*, mà số khác nhau thì lúc nào cũng cho đường khác nhau." Bút chì của cậu chạy vun vút. "Đường cũ là $(1,0)$. Đường mới là $(10,1)$, vì nó thành $(21;2{,}1)$. Hai con đường! Bản đồ của em đây."

Đó là một ý hay. Hay đến nỗi trong chốc lát không ai nói gì, và ngay cả bà Sorrel cũng nhìn dải vải với vẻ kính trọng.

"Cháu vẽ đi," giáo sư nói.

Oliver quỳ xuống sàn gỗ với viên phấn. Con phố thứ nhất chạy thẳng dọc bến tàu. Con phố thứ hai bắt đầu từ cùng một góc rồi tách sang một bên, nhưng chỉ một chút thôi, như hai người vừa cãi nhau mà vẫn phải về chung một đường.

"Thế mỗi trống một bước dây thì nhà ở đâu?" Alice hỏi.

Cậu tính. "Số một trên phố mới," cậu nói chậm rãi. "Và số trừ chín trên phố cũ."

$$\begin{pmatrix}1\\1\end{pmatrix}=\begin{pmatrix}10\\1\end{pmatrix}-9\begin{pmatrix}1\\0\end{pmatrix}$$

"Có một bước dây mà đi xa thế," bà Sorrel nói.

"Tại vải dày quá. Quấn vải vào thì nó không hẳn là cái tời *này* nữa. Cháu sẽ lấy cái gì mỏng hơn." Với một tờ giấy xé trong sổ, bánh xe cuốn gấp 2,01 lần. Lúc này số nhà là trừ chín mươi chín. Với tờ giấy bạc gói thanh sô-cô-la cuối cùng của bà Sorrel, thứ mỏng đến mức gần như không có, số nhà là trừ chín trăm chín mươi chín, và ở tận cuối bến tàu, một chiếc giày cũng che được cả hai con phố.

![Hình 3. Tấm bản đồ của Oliver. Dải quấn trên bánh xe càng mỏng thì con phố thứ hai càng sát con phố thứ nhất, và muốn đến đâu cũng phải đi càng xa. Bỏ dải quấn đi thì chỉ còn một con phố.](figs/3-streets.svg)

Oliver ngồi bệt xuống gót chân.

"Nếu anh gỡ nó ra," cậu nói, "thì hai con phố là một."

Không ai trả lời. Cậu gỡ tờ giấy bạc khỏi bánh xe, đưa trả bà Sorrel. Hai giờ hai mươi phút.

"Nó không có bản đồ," cậu nói. "Anh sai rồi. Cái chốt là của em."

Alice cứ tưởng mình sẽ vui.

## Cỗ bài

"Nhưng nó vẫn phải lên," bà Sorrel nói. "Có bản đồ hay không cũng thế."

Giáo sư không nói gì. Nhưng ông đã đặt cỗ bài hôm thứ hai lên cái thùng, và một lần nữa ông đẩy nó bằng một ngón tay.

Alice nhìn cỗ bài, rồi nhìn cái bảng ghi mỗi trống một bước dây.

"Nó gấp đôi," cô nói. "Dù còn làm gì khác thì lúc nào nó cũng gấp đôi. Vậy mình bỏ phần gấp đôi ra đi." Cô chia dòng sau vòng thứ nhất cho 2, dòng tiếp theo cho 4, dòng tiếp nữa cho 8.

| Vòng | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| Trái, bỏ phần gấp đôi | 1 | 1,5 | 2 | 2,5 | 3 |
| Phải, bỏ phần gấp đôi | 1 | 1 | 1 | 1 | 1 |

"Bên phải đứng yên," Oliver nói. Cậu đã định không nhìn, nhưng không nhịn được. "Còn bên trái thì tăng một nửa. Lần nào cũng *đúng* một nửa."

"Là cỗ bài đấy," Alice nói. "Nó trượt. Trận bão chỉ làm nó thêm có thế thôi. Mỗi vòng nó gấp đôi mọi thứ, rồi đẩy đầu trái lên trước một đoạn bằng nửa bên phải. Nó không có con đường thứ hai, nhưng nó có một bước chân."

Thế còn một người lúc nào cũng đi quá nửa bước thì bạn làm gì với họ?

Lần này đến lượt bạn quấn dây. Khoan nhìn xuống cuối trang.

::: {.play #level-sail}
![](figs/play-still.svg)

**Cánh buồm xuất phát.** Hãy quấn dây bằng tay lên hai cái trống, rồi quay tời. Hai đầu thanh gỗ đều phải dừng ở 24 bước. Có nhiều hơn một cách. Cách nào phải quấn tay ít nhất? Trên giấy: sau mỗi vòng, trái mới bằng hai lần trái cũ cộng một lần phải cũ, còn phải mới bằng hai lần phải cũ.
:::

"Thì cho họ xuất phát sau," Alice nói. "Hai vòng là hai nửa bước. Tức là đúng bằng cả bên phải. Vậy đầu trái phải xuất phát sau đúng bằng cả bên phải."

"Bên phải sáu," Oliver nói. "Vậy bên trái phải ít hơn sáu là sáu." Cậu ngừng lại. "Thế là không có gì. Em định quấn *không bước nào* à?"

"Em định quấn không bước nào."

Bà Sorrel nhìn thanh gỗ nằm trên sàn. Một sợi dây quấn căng, còn sợi kia thõng xuống như dây giày. Ba mươi năm nay bà chưa thấy ai kéo buồm kiểu ấy, và bà nói thẳng như thế. Rồi bà quay tay quay.

$$\begin{pmatrix}0\\6\end{pmatrix}\longmapsto\begin{pmatrix}6\\12\end{pmatrix}\longmapsto\begin{pmatrix}24\\24\end{pmatrix}$$

Đầu phải lên một mình, sáu bước, chín, mười hai, và thanh gỗ dựng lên như cái thang. Rồi đầu trái tỉnh dậy đuổi theo, mỗi lúc một nhanh. Có một khoảnh khắc hai đầu cao bằng nhau, và đúng khoảnh khắc ấy hai cái móc kêu *tách*.

Cánh buồm xuất phát mở ra trong gió đêm, đỏ và trắng, thẳng như một bức tranh.

Đêm ấy giáo sư viết một câu, và lần này ông viết vào cả hai quyển sổ:

> *Phương trình cho cháu biết một con số được gọi mấy lần. Hãy đến ngăn kéo mà đếm xem ai đến.*

## Bí mật toán học

Với mỗi trị riêng có hai cách đếm, và chúng có hai cái tên.

**Bội đại số** là số lần phương trình nói con số ấy. Với $(\lambda-2)^2$ thì nó là 2. **Bội hình học** là số con đường độc lập trong ngăn kéo của nó, tức là số chiều của $E_\lambda$. Phương trình đếm được cái thứ nhất, còn muốn đếm cái thứ hai thì phải mở ngăn kéo.

| Cỗ máy | Con số | Phương trình nói | Số đường trong ngăn |
| --- | --- | --- | --- |
| Cái tời thứ hai trước trận bão | 2 | hai lần | 2 |
| Cái tời thứ hai sau trận bão | 2 | hai lần | 1 |
| Cái trục có ba sợi dây | 1 | hai lần | 2 |
| Cỗ bài | 1 | hai lần | 1 |

Hai số đếm ấy không phải muốn ra sao cũng được:

$$1\le\text{bội hình học}\le\text{bội đại số}$$

Có ít nhất một con đường, vì không có đường thì con số ấy đã chẳng phải là trị riêng. Và số đường không bao giờ nhiều hơn số lần gọi. Nếu ngăn kéo của $\lambda$ có $g$ con đường độc lập, hãy lấy chúng làm $g$ con phố đầu tiên của một tấm bản đồ. Trên tấm bản đồ ấy, $\lambda$ đứng $g$ lần trên đường dốc, nên phương trình phải nói nó ít nhất $g$ lần.

Bây giờ có thể chữa lại câu của Oliver. Nếu mọi nghiệm của phương trình đều là số thực, thì một cỗ máy có tấm bản đồ gồm những con đường riêng của nó đúng khi, với mỗi con số, gọi bao nhiêu lần thì có bấy nhiêu con đường đến. Con số nào chỉ được gọi một lần thì không thể có chuyện gì. Bạn chỉ cần mở ngăn kéo ra xem khi một con số được gọi từ hai lần trở lên.

Còn khi không có bản đồ thì vẫn có một bước chân. Hãy tách cái tời thành phần gấp đôi và phần trượt:

$$\begin{pmatrix}2&1\\0&2\end{pmatrix}=2I+N\qquad N=\begin{pmatrix}0&1\\0&0\end{pmatrix}\qquad N^2=0$$

Nếu chỉ trượt bằng $N$ hai lần liền thì chẳng còn lại gì. Vì thế bước chân lúc nào cũng dài như nhau, và $n$ vòng viết ra thật dễ:

$$\begin{pmatrix}2&1\\0&2\end{pmatrix}^n=\begin{pmatrix}2^n&n\,2^{n-1}\\0&2^n\end{pmatrix}$$

Cỗ máy nào có đủ mọi nghiệm thì cũng tách được như thế, thành những phần kéo giãn và những phần bước đi. Cách viết ấy gọi là **dạng Jordan**. Alice ghi cái tên này vào trang cuối quyển sổ, nơi cô để dành những thứ cho năm sau.

## Câu đố

1. Một cỗ máy cho ba sợi dây có các con số $\begin{pmatrix}3&1&0\\0&3&0\\0&0&3\end{pmatrix}$. Phương trình nói số 3 mấy lần, và có mấy con đường đến?
2. Cỗ máy $\begin{pmatrix}3&1\\-1&1\end{pmatrix}$ trông chẳng giống cái tời thứ hai chút nào. Hãy tìm con số và con đường của nó.
3. Bà Sorrel muốn quay tời một vòng chứ không phải hai. Bà phải quấn bao nhiêu dây lên mỗi trống? Và vì sao bà không thể quay ba vòng?
4. Với những số $b$ nào thì cỗ máy $\begin{pmatrix}1&b\\0&4\end{pmatrix}$ có bản đồ?

::: answers
**1.** Ba lần, nhưng chỉ có hai con đường đến: $y$ phải bằng không, còn $x$ và $z$ thì tùy ý. Vậy nó không có bản đồ. **2.** Đường dốc cộng lại bằng 4 và định thức bằng 4, nên phương trình là $(\lambda-2)^2=0$. Con số là 2, và con đường duy nhất đi qua $(1,-1)$. Nó cùng loại với cái tời kia, chỉ là nhìn trên một tấm bản đồ khác. **3.** Sáu bước bên trái và mười hai bước bên phải, tức là quấn tay mười tám bước chứ không phải sáu. Với ba vòng thì trống phải cần 3 bước, còn trống trái phải bắt đầu từ $-1{,}5$. Không cái trống nào chứa ít hơn không. **4.** Với mọi số. Hai con số 1 và 4 khác nhau, mỗi số được gọi một lần, nên có hai con đường đến.
:::

## Chỗ câu chuyện nói chưa thật

Không cái tời thật nào cuốn thêm được đúng bằng số dây nó đang có. Trống như thế chỉ vài vòng là đầy, nên cái tời trong truyện chỉ quay hai vòng. Thanh gỗ thật cũng sẽ không lịch sự đứng chờ khi nó đã dựng lên như cái thang. Nhưng dải vải của Oliver thì thật hơn vẻ ngoài. Gần như cỗ máy nào cũng có bản đồ, và nếu gặp một cỗ máy không có, chỉ cần thay đổi mỏng như tờ giấy bạc là nó có ngay. Chỉ có điều tấm bản đồ ấy không ai dùng được. Một chiếc máy tính phải làm việc với hai con phố sát nhau như thế sẽ phải trừ những số nhà rất lớn cho nhau, và khi trừ thì nó đánh mất những chữ số cuối.

## Trên bến tàu

Bốn giờ, đoàn thuyền cá ra khơi. Từng chiếc một đi qua dưới cánh buồm xuất phát, và chiếc nào cũng rung chuông.

Oliver không rung gì cả. Cậu ngồi trên cái thùng, quyển sổ mở ở trang có cái khung. Cậu gạch đi một chữ. Rồi vì là người thật thà, kể cả lúc bốn giờ sáng, cậu viết ra tất cả:

::: verse
| Phương trình réo gọi hai lần,
| Mà trong ngăn có một thân bước ra.
| Đếm tên, chẳng đếm đường xa,
| Thì đêm nay đúng anh là người thua.
:::

*Cỗ máy ~~nào cũng~~ có một tấm bản đồ như thế nếu có đủ đường đến*, dòng bên dưới viết.

"Ý dùng dải vải hay lắm," Alice nói.

"Hay cho một cái tời khác."

Cô không biết đáp thế nào, nên cô ngồi xuống cái thùng, bên cạnh cậu. Cái thùng chỉ vừa cho một người rưỡi. Cái chốt của cánh buồm xuất phát nằm trong túi cô. Nó bằng sắt, và nặng hơn vẻ ngoài của nó.

"Vẫn còn may," bà Sorrel nói, bà vốn không giỏi an ủi người khác. "Một con đường thì cũng là đường."

"Còn tệ hơn được nữa ạ?" Oliver hỏi. "Có cỗ máy nào không có con đường nào không?"

Alice định nói là không. Nhưng giáo sư đã quay người lại, và ông đang nhìn lên đồi, về phía ngôi nhà của mình. Lúc này trời không một gợn gió. Ánh sáng xám đầu tiên đã chạm mái nhà, và trên đó, chiếc chong chóng đang quay, và quay, và quay.

## Hai tấm thẻ trong ngăn kéo của giáo sư

*Điều gì viết trên thẻ đều có thật. Còn lại là truyện.*

::: card
**Người ấy là ai? · Người kỹ sư và hai người trùng tên**

Camille Jordan sinh năm 1838 ở Lyon. Ông học để làm kỹ sư và đã làm kỹ sư thật, lúc đầu ở Privas, rồi ở Chalon-sur-Saône, rồi ở Paris, vừa làm vừa viết toán. Quyển sách lớn của ông về các phép thế ra đời năm 1870, và trong đó có cái dạng mà Alice ghi ở trang cuối. Ông có tám người con, và ba trong sáu người con trai mất trong Chiến tranh thế giới thứ nhất. Trong toán học còn hai cái tên giống tên ông mà không phải ông. Jordan trong "phép khử Gauss-Jordan" là Wilhelm Jordan, người đo đạc đất đai ở Đức. Jordan trong "đại số Jordan" là nhà vật lý Pascual Jordan. Ba người có cùng một tên, nên phải mở ngăn kéo ra mới biết ai đến.

*Nguồn: MacTutor, "Camille Jordan"; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", vần J.*
:::

::: card
**Chuyện xảy ra thế nào? · Vải và sách**

Nếu đẩy cho cỗ bài trượt đi, nó thành nghiêng, nhưng vẫn là từng ấy lá bài. Vậy nó vẫn chiếm đúng từng ấy chỗ. Bonaventura Cavalieri, người dạy toán ở Bologna, đã dựng cả một phương pháp trên những ý nghĩ như thế. Năm 1647, năm ông mất, ông mời người đọc hãy coi các hình phẳng như tấm vải dệt bằng những sợi chỉ song song, và các vật thể như quyển sách làm bằng những trang giấy song song. Ông biết hình ảnh ấy chưa đúng ở chỗ nào, và ông nói ra ngay: chỉ thật và giấy thật thì có bề dày, và chỉ có một số hữu hạn. Ở Trung Quốc, Tổ Xung Chi và con trai đã dùng chính ý ấy để tính thể tích quả cầu từ hơn một nghìn năm trước đó.

*Nguồn: Cavalieri, Exercitationes geometricae sex, 1647, trang 3 và 4, theo bản dịch; Wikipedia, "Cavalieri's principle".*
:::

::: links
**Truyện sau:** 8.6, *Mũi tên bước vào thế giới số ảo*. Chiếc chong chóng không có con đường nào cả, và Alice bảo là chẳng có gì để tìm.

**Quay lại:** 8.1, *Mũi tên không chịu đổi phương*, nơi bạn có thể tự tay đẩy cỗ bài, và 8.3, *Một gia đình những mũi tên bất biến*, nơi một con số được gọi hai lần mang đến cả một bức tường.

**Bưu thiếp từ ga F1** (Vương quốc Vì Sao): *"Oliver thân mến, chúng tôi có một cái kệ dành cho những câu bắt đầu bằng chữ Mọi. Phần lớn quay về với một chữ bị gạch. Câu của cậu có nhiều bạn lắm. Edmund & Sons, chi nhánh Ngã Tư."*

**Bưu thiếp từ ga A2** (Những chiều không nhìn thấy): *"Alice thân mến, cái tên ở trang cuối đang đợi cô ở đây. Nó đi kèm một bộ cầu thang nhỏ, và không hai căn phòng nào có bộ giống nhau. Edmund & Sons, chi nhánh Gác Mái."*

**Trong Math3 Handbook:** A1, mục 8.5, định nghĩa `def:algebraic-multiplicity` và `def:geometric-multiplicity`, định lý `thm:multiplicity-bound` và nhận xét `rem:eig-jordan`.
:::

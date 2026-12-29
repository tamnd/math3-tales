---
title: Phương pháp bí mật của ông Cramer
---

::: sofar
**Chuyện đã qua.** Mọi thứ đã sẵn sàng. Kho thóc có dấu, thửa ruộng có dấu, chỉ còn việc ký vào tờ giấy đất. Trưa Chủ nhật, ông thư ký sẽ từ lâu đài xuống. Từ tối thứ Bảy, tờ giấy nằm ngoài ruộng, trên chiếc bàn gấp của cô Gwen, có hòn đá chặn lên. Và trong đêm, Alice với Oliver nghe thấy một con ngỗng của ông Gregory kêu lên, nghe rất hài lòng.
:::

Tờ giấy vẫn còn đó. Hòn đá cũng còn đó. Giữa hai thứ là hai cái lỗ.

*Từ hòn đá góc, đi (lỗ thủng) lần dọc bức tường và (lỗ thủng) lần dọc hàng rào. Giếng ở đấy.*

"Nó ăn mất mấy con số rồi," cô Gwen nói. Cô giơ tờ giấy lên trời, và qua đó người ta nhìn thấy hai mẩu nhỏ của buổi sáng Chủ nhật. "Đúng mấy con số thôi. Còn lại vẫn nguyên."

"Số thì tôi viết bằng mực mộc qua," bà Queenie nói. "Cho nó ngọt."

Con ngỗng đứng cạnh bàn, mắt nhìn đi đâu đâu.

"Con này xưa nay vẫn ham đọc," ông Gregory nói.

![Hình 1. Thiếu mất hai con số. Con ngỗng biết đấy, nhưng nó giữ trong bụng.](figs/1-deed.svg)

"Thế hai số ấy là mấy ạ?" Alice hỏi.

"Tôi biết đâu đấy," bà Queenie nói. "Tôi chép từ tờ giấy cũ sang. Chép thì ai lại đi *đọc*. Còn tờ cũ thì sáng nay tôi nhóm bếp rồi."

## Công thức chưa ai nấu được

"Thì mình đo lại," Oliver nói. "Giếng ở đâu ạ?"

Cái giếng thì dễ tìm. Nó nằm trên đá, sáu mươi năm nay chưa nhúc nhích. Cô Gwen đã ghi nó theo ô vuông trong sổ, tính từ hòn đá góc thì chín ô về đông, tám ô lên bắc.

"Vậy cô cứ viết *chín* với *tám*," Oliver nói.

"Trong giấy không nói ô. Trong giấy nói tường với hàng rào." Cô Gwen đặt bản vẽ cổ nhất xuống bên cạnh. "Bức tường đi ba ô về đông, một ô lên bắc. Hàng rào hồi ấy đi một ô về đông, hai ô lên bắc. Câu này ông thư ký thuộc lòng. Chỉ cần số khác với sáu mươi năm trước là ông ấy biết ngay."

$$\text{tường}=\begin{pmatrix}3\\1\end{pmatrix}\qquad\text{hàng rào}=\begin{pmatrix}1\\2\end{pmatrix}\qquad\text{giếng}=\begin{pmatrix}9\\8\end{pmatrix}$$

"Mấy lần tường, mấy lần hàng rào thì thành cái giếng?" Alice nói.

"Hai phép tính, hai ẩn số. Để anh *kéo*," Oliver nói, rồi lật mặt sau một tờ khai thuế.

Nhưng bà Queenie đã vào nhà, rồi trở ra với một quyển sách nấu ăn phải buộc dây mới khỏi rời từng tờ. "Bà tôi có món cho việc này đấy," bà nói. "Ở tít cuối sách, sau các loại mứt. Nhà tôi ba đời đem ra làm bánh. Lần nào cũng kết thúc bằng bột mì trên trần nhà."

*Phương pháp bí mật của ông Cramer. Để biết trong cả mẻ có bao nhiêu phần của một thứ. Lấy thứ ấy ra. Đặt cả mẻ vào chỗ nó. Đo. Chia cho số đo lúc trước.*

"Chẳng thấy có mộc qua," ông Gregory nói.

"Chẳng thấy có *gì* cả," bà Queenie nói. "Khổ thế đấy."

Alice đọc hai lần. Rồi cô nhìn bản vẽ. Có hai cạnh, bức tường và hàng rào, ở giữa là thửa ruộng, và con số của nó là năm.

"Lấy thứ ấy ra," cô lẩm bẩm, và lấy tay che bức tường đi. "Đặt cả mẻ vào chỗ nó." Tay kia cô kẻ một đường từ hòn đá góc đến tận cái giếng. "Thế là thành một thửa ruộng mới. Một cạnh là giếng, một cạnh là hàng rào."

$$\begin{vmatrix}9&1\\8&2\end{vmatrix}=9\cdot2-8\cdot1=10$$

Thửa ruộng ấy dài và hẹp, con số của nó là mười. Lúc trước là năm. Bạn đã thấy công thức muốn nói gì chưa? Hãy tự tay thử trước khi đọc tiếp. Bạn được đẩy cái giếng đi, nhưng chỉ được đẩy dọc theo hàng rào.

::: {.play #well-finder}
![](figs/play-still.svg)

**Mấy lần tường, mấy lần hàng rào?** Thửa ruộng xanh có hai cạnh là giếng và hàng rào. Hãy đẩy đầu bên kia dọc theo hàng rào và nhìn con số trên tấm biển. Khi đầu ấy nằm đúng trên đường của bức tường, bạn đếm được ngay. Rồi hãy nói phải đi mấy lần tường, mấy lần hàng rào thì tới giếng. Có bốn cái giếng, và cuối cùng là một chỗ mà tường với hàng rào nằm trên cùng một đường thẳng. Nếu chơi trên giấy, hãy vẽ tường, hàng rào và giếng lên giấy kẻ ô, rồi từ giếng đi lùi từng lần hàng rào một.
:::

## Cái giếng biết trượt

"Mười chia năm được hai," Alice nói. "Hai lần tường!"

"Biết đâu ăn may," cô Gwen nói. Làm nghề đo đất thì phải cẩn thận. "Sao lại là số lần tường? Trong đó có cả hàng rào nữa mà."

Câu hỏi ấy hay. Alice mang nó đi quanh bàn một vòng. Cô nhớ đến món mộc qua đóng bánh của bà Queenie, cái bánh cắt lát có thể xô nghiêng mà chẳng to ra cũng chẳng nhỏ đi. Nếu xô *dọc theo hàng rào* ...

"Cháu dời cái giếng được không ạ?" cô hỏi.

"Nó nằm trên đá đấy," ông Gregory nói.

"Cháu chỉ dời trên giấy thôi."

Cô đặt ngón tay lên cái giếng và đẩy lùi một lần hàng rào. Cạnh bên kia của thửa ruộng trượt đi trên chính đường của nó, và thửa ruộng vẫn là mười. Cô đẩy thêm một lần hàng rào, vẫn là mười. Cô đẩy lần thứ ba. Bây giờ ngón tay cô nằm trên bức tường, nói cho đúng là trên đường kéo dài của bức tường. Nó nằm đúng chỗ mà bức tường *thứ hai* sẽ kết thúc.

"Đây rồi!" Alice kêu lên. "Nhìn này. Bây giờ là hai thửa ruộng, thửa nọ nối thửa kia. Dài đúng hai bức tường. Mà từ nãy đến giờ nó vẫn là mười." Cô nói mỗi lúc một nhanh. "Mấy lần hàng rào trong cái giếng chẳng tính vào đâu cả! Cháu đi dọc hàng rào thì thửa ruộng có hàng rào không hề hay biết. Nó chỉ biết có tường thôi. Thế là mình hỏi được *riêng* số lần tường."

"Còn số lần hàng rào?" cô Gwen hỏi.

"Thì cháu để yên bức tường và lấy hàng rào ra."

$$\begin{vmatrix}3&9\\1&8\end{vmatrix}=3\cdot8-9\cdot1=15$$

"Mười lăm chia năm," Alice nói.

![Hình 2. Lùi ba lần hàng rào, cái giếng nằm lên đường của bức tường. Con số vẫn là mười.](figs/2-slide.svg)

"*Hai và ba!*" hai giọng cùng kêu lên một lúc.

Một giọng là của Alice. Giọng kia từ dưới gầm bàn vọng ra, nơi Oliver ngồi trong bóng râm với tờ khai thuế.

"Ba x cộng y bằng chín," cậu vừa nói vừa bò ra. "Còn x cộng hai y bằng tám. Gấp đôi dòng đầu, bớt đi dòng sau, còn lại năm x bằng mười. Anh xong trước."

"Em xong trước!"

"Hai đứa bằng nhau chằn chặn," ông Gregory nói. "Phải tôi thì tôi hỏi con ngỗng."

![Hình 3. Ba thửa ruộng của Alice. Năm, mười và mười lăm.](figs/3-fields.svg)

Bà Queenie cầm lại quyển sách nấu ăn. Bà đọc trang ấy thêm một lần, thật chậm, rồi nhìn nó như người ta nhìn một ông hàng xóm bị mình nghĩ oan suốt sáu mươi năm.

"Hóa ra chưa bao giờ là chuyện *bánh*," bà nói.

## Mười một thửa ruộng

"Nhưng cách của em hay hơn," Alice nói, trong lúc cô Gwen viết hai con số vào hai cái lỗ, lần này bằng mực thường. "Nhìn là biết *vì sao*."

"Cách của anh nhanh hơn," Oliver nói. "Thử có mười thứ xem. Mười ẩn số, như ngọn đồi hôm thứ Sáu ấy. Em cần mấy thửa ruộng?"

Alice đếm. Một thửa để nguyên mọi thứ. Rồi mỗi thứ lấy ra lại thêm một thửa. "Mười một."

"Mười một con số to đùng! Thửa nào cũng dùng dây mà kéo thì hết hơn ba nghìn bảy trăm phép nhân. Anh kéo một lần cho tất cả, mất bốn trăm ba mươi."

"Nhưng nếu em chỉ muốn biết *một* trong mười thứ, em khỏi phải nhìn đến chín thứ kia."

"Thế vẫn cần hai thửa. Vẫn nhiều hơn anh."

Alice nghĩ một lúc. Tiếc thay, đúng thật. "Nhưng nếu trong đó là chữ chứ không phải số," cô nói, "thì dây của anh rối tung lên, còn em viết gọn trong một dòng."

Oliver nghĩ một lúc. Tiếc thay, cũng đúng thật.

"Thế ngộ nhỡ số năm kia là số không thì sao?" có người hỏi. Ông thư ký đứng ngay sau lưng họ, mặc chiếc áo đẹp, và lần này không đội mũ ngủ. Lúc ấy là mười hai giờ kém mười lăm.

"Thì tường với hàng rào nằm trên cùng một đường thẳng," Alice nói. "Ở giữa chẳng có ruộng nào, và cháu không chia được ạ."

"Còn cái giếng?"

"Nếu nó ở ngoài đường thẳng thì không bao giờ tới được," Oliver nói. "Còn nếu nó ở trên đường thẳng thì có cả đống lối đi. Công thức không nói được là trường hợp nào. Chỗ đó thì *phải* kéo ạ."

Ông thư ký gật đầu, như thể đó là điều cuối cùng ông còn muốn biết.

![Hình 4. Tường và hàng rào nằm trên một đường thẳng. Tới cái giếng thứ nhất thì không có lối nào, tới cái thứ hai thì có nhiều lối.](figs/4-line.svg)

## Bí mật toán học

Ta tìm hai số $x$ và $y$ sao cho $x\,\mathbf a+y\,\mathbf b=\mathbf c$. Trong truyện, $\mathbf a$ là bức tường, $\mathbf b$ là hàng rào và $\mathbf c$ là cái giếng. Thửa ruộng có hai cạnh $\mathbf c$ và $\mathbf b$ là

$$\det(\mathbf c,\mathbf b)=\det(x\,\mathbf a+y\,\mathbf b,\ \mathbf b)=x\det(\mathbf a,\mathbf b)+y\det(\mathbf b,\mathbf b)=x\det(\mathbf a,\mathbf b)$$

Phần cuối biến mất, vì hai cạnh mà là một thì không có đất. Thế là chỉ còn việc chia. Đó là **quy tắc Cramer**, và nó đúng với bao nhiêu ẩn số cũng được:

$$x_i=\frac{\det A_i}{\det A}$$

Trong $A_i$, cột thứ $i$ của bảng $A$ được lấy ra và vế phải được đặt vào chỗ ấy. Quy tắc cần $\det A\neq0$.

Nếu làm việc này một lần cho mọi cái giếng có thể có, ta được công thức cho đường về. Với bốn con số thì nó ngắn đủ để học thuộc:

$$\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$$

Với bảng lớn hơn, ở đó là các phần bù đại số của truyện 7.5, có hàng và cột đổi chỗ cho nhau. Bảng ấy tên là **ma trận phụ hợp**.

| Số ẩn | Oliver, một lần kéo cho tất cả | Alice, mọi thửa ruộng đều dùng dây |
|---|---|---|
| 2 | 6 | 11 |
| 10 | 430 | 3.739 |

Bảng này đếm số phép nhân và phép chia. Vì thế gặp hệ lớn người ta dùng cách của Oliver. Quy tắc Cramer là để nhìn, để chứng minh, và để dùng khi có chữ.

## Thử tại nhà: chiếc cúc giấu

Trò này chơi hai người, với giấy kẻ ô. Hãy vẽ một hòn đá góc, và từ đó vẽ hai mũi tên. Một mũi tên sang phải hai ô, lên một ô, mũi kia sang phải một ô, lên ba ô. Người thứ nhất nghĩ thầm hai số nhỏ, đi dọc mũi tên thứ nhất bấy nhiêu lần, dọc mũi tên thứ hai bấy nhiêu lần, rồi đặt một chiếc cúc vào đó. Người kia chỉ nhìn thấy chiếc cúc, và phải tìm ra hai số bằng ba thửa ruộng.

![Hình 5. Chiếc cúc nằm ở (8, 9). Người thứ nhất đã nghĩ đến hai số nào?](figs/5-button.svg)

Với chiếc cúc trong hình, ba thửa ruộng là $2\cdot3-1\cdot1=5$, rồi $8\cdot3-1\cdot9=15$ và $2\cdot9-8\cdot1=10$. Vậy hai số là ba và hai. Bây giờ hãy lấy ngón tay đi thử. Dùng số âm cũng được, khi ấy chiếc cúc có thể nằm ở phía sau hòn đá góc.

## Câu đố

1. Chuồng gà ở $(7,4)$. Từ hòn đá góc, đi mấy lần tường và mấy lần hàng rào cũ thì tới?
2. Con bù nhìn đứng ở $(1,-3)$, phía nam bức tường. Dùng tường và hàng rào thì đi tới nó thế nào?
3. Ở một thửa ruộng khác, bức tường là $(2,1)$ và hàng rào là $(4,2)$. Một cái cọc ở $(6,3)$, một cái ở $(5,4)$. Công thức nói gì, và sự thật là gì?

::: answers
**1.** Hai thửa ruộng là $7\cdot2-1\cdot4=10$ và $3\cdot4-7\cdot1=5$, vậy hai lần tường và một lần hàng rào. **2.** Hai thửa ruộng là $1\cdot2-1\cdot(-3)=5$ và $3\cdot(-3)-1\cdot1=-10$. Tức là một lần tường, rồi hai lần hàng rào đi ngược. **3.** Công thức không nói gì, vì ruộng của hai cạnh này mang số 0 và không chia được cho nó. Tới $(6,3)$ thì có nhiều lối, chẳng hạn ba lần tường, hoặc một lần tường và một lần hàng rào. Tới $(5,4)$ thì không có lối nào.
:::

## Chỗ câu chuyện nói chưa thật

Alice bảo có thể hỏi riêng số lần tường. Điều ấy đúng, nhưng chỉ rẻ khi có hai hay ba ẩn số. Còn các con số của Oliver thì coi bước nào cũng như bước nào. Máy tính còn có nỗi lo khác, chẳng hạn chuyện làm tròn, và khi con số ở dưới gần bằng không thì cả hai cách đều lung lay.

Quy tắc của ông Cramer cũng không nằm sau các loại mứt. Ông in nó ở cuối một quyển sách viết về đường cong.

## Trên bến tàu

Còn một lúc nữa mới đến trưa, mà trời thì nóng. Thế là hai anh em chạy xuống bến tàu, thả chân xuống nước, và Oliver đem công thức nấu ăn ra hát, vì hát được.

::: verse
| Một phần cứ lấy hẳn ra,
| đem nguyên cả mẻ thay qua chỗ này.
| Số xưa chia với số nay,
| phần kia bao bận, biết ngay tức thì.
:::

Lúc họ trở lên ruộng, chuông lâu đài đang điểm mười hai tiếng. Ông Gregory đã ký xong, chữ to tướng. Bà Queenie cầm bút trong tay. Chỉ còn thiếu tên bà.

*Tõm.*

Tất cả quay lại. Con ngỗng đi bơi. Nó bơi vòng vòng, ngay giữa thửa ruộng, trên mặt ao.

Bà Queenie hạ bút xuống.

"Trong giấy viết gì về cái *ao*?" bà hỏi.

Trong giấy không viết gì về cái ao. Ông thư ký xem cả mặt sau.

"Việc đã bắt đầu lúc giữa trưa thì được làm cho xong trước khi mặt trời lặn," cuối cùng ông nói. Ông ngồi xuống thành giếng và lấy ra một cái bánh mì kẹp. "Nhưng ruộng có lỗ thì tôi không đóng dấu. Cái ao rộng bao nhiêu?"

## Hai tấm thẻ trong ngăn kéo của giáo sư

*Điều gì viết trên thẻ đều có thật. Còn lại là truyện.*

::: card
**Người ấy là ai? · Hai giáo sư chung một ghế**

Năm 1724, ở Geneva có ba người cùng muốn làm giáo sư. Một người lớn tuổi và giàu kinh nghiệm, hai người kia mới 20 và 21 tuổi. Thành phố không biết chọn ai, bèn tìm chỗ cho cả ba. Hai người trẻ, Gabriel Cramer và Giovanni Ludovico Calandrini, phải chung một ghế, chung cả lương. Nhưng mỗi người được đi xa hai hoặc ba năm, trong lúc ấy người ở lại làm hết mọi việc và lĩnh hết tiền. Bạn bè gọi họ là Castor và Pollux, như cặp song sinh trên trời. Năm 1750, Cramer in quy tắc của mình trong phần phụ lục một quyển sách về đường cong. Ông cần nó để tìm đường cong đi qua những điểm cho trước.

*Nguồn: MacTutor History of Mathematics, "Gabriel Cramer" và "Matrices and determinants".*
:::

::: card
**Định lý này của ai? · Vị giáo sư trên tường thành**

Quy tắc Cramer cho hai và ba ẩn số đã được in trước đó hai năm, trong một quyển sách của Colin Maclaurin. Ông viết nó trong những năm 1730, nhưng mãi đến 1748 sách mới ra, và lúc ấy ông đã mất. Năm 1745, khi một đạo quân tiến về Edinburgh, Maclaurin được giao lo việc tường thành. Ông kể rằng mình đã "làm việc ngày đêm". Chẳng ăn thua, thành phố mở cổng, và ông phải chạy trốn. Đường về gặp cái rét mùa đông và một cú ngã ngựa. Ông lâm bệnh và mất vào mùa hè năm sau.

*Nguồn: MacTutor History of Mathematics, "Colin Maclaurin" và "Matrices and determinants".*
:::

::: links
**Truyện sau:** 7.8, *Khi cả thế giới co lại*, về một cái ao tròn ở trong sổ mà ngoài đồi lại không tròn.

**Quay lại:** 7.2, *Ba điều luật của người đo đất*, có món mộc qua đóng bánh xô nghiêng được.

**Bưu thiếp từ ga S9** (Nhà máy xi-rô): *"Alice thân mến, hai phần thứ này, ba phần thứ kia, việc ấy chúng tôi làm suốt ngày. Nhưng chưa ai bảo rằng có thể nếm riêng hai phần đầu. Edmund & Sons, chi nhánh Xi-rô."*

**Bưu thiếp từ ga P2** (Phòng Cân và Ngờ): *"Oliver thân mến, cháu bảo cháu xong trước. Alice bảo Alice xong trước. Chúng tôi đã cân cả hai lời khai, và ngờ hai bên ngang nhau. Edmund & Sons, chi nhánh Ngờ vực."*

**Trong Math3 Handbook:** A1, mục 7.7, định nghĩa `def:adjugate`, mệnh đề `prop:adjugate` và hệ quả `cor:cramer`. Số không nằm ở dưới là cái bẫy `pit:cramer-singular`.
:::

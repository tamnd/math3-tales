---
title: Một vương quốc bên trong vương quốc
form: 2
quote: "Cái gì cũng mở cả, miễn là cậu đến tận nhà mà hỏi."
by: "Ông thư ký, sau bữa trưa"
---

Người ta đi xa thường mua bưu thiếp mang về. Ông Möbius thì mua bản đồ, mỗi thành phố một tấm, miễn là ông đã từng xâu kim ở đó. Ông cất bản đồ trong một chiếc túi da nâu, chung với cây kéo, lọ hồ dán và một cuộn giấy. Ông là thợ may, và mấy hôm nay ông ở chơi nhà giáo sư Abel. Giữa bữa sáng, ông đẩy đĩa bơ sang một bên rồi trải lên bàn tấm bản đồ của cả xứ Topolia.

"Đất nước đẹp thật," ông nói, "nhưng rộng quá, tôi mặc không vừa. Tôi chỉ xin khu vườn của giáo sư thôi." Rồi ông cầm kéo, cắt men theo hàng rào. Khu vườn rời ra gọn gàng. Phần còn lại của đất nước trượt xuống gầm bàn, và con mèo ngồi luôn lên đó.

Thế là khu vườn nằm một mình giữa mấy tách trà. Ở Topolia không ai đo đạc gì cả. Muốn thành một thế giới thì phải có bản danh sách các tập mở, mà **tập mở** là một vùng mà ai ở trong ấy cũng còn chút chỗ trống quanh mình. Tập mở nào chứa một điểm thì gọi là một **lân cận** của điểm ấy. Có điều những vùng ấy đều được vẽ cho cả nước. Cô bé Alice nhìn mảnh giấy nhỏ trên bàn. Bây giờ ai sẽ lập danh sách cho riêng khu vườn?

## Phần ở lại sau nhát kéo

Trước khi cắt, ông Möbius đã tô xanh một vùng. Vùng ấy phủ một góc vườn và ba ngôi nhà ở con phố phía sau. Ba ngôi nhà giờ nằm dưới gầm bàn. Trong vườn còn lại một góc màu xanh.

![Hình 1. Vùng màu xanh trước và sau khi cắt. Trong mọi hình của chúng ta, mép nét đứt không thuộc về tập, mép nét liền thì thuộc về tập.](figs/01-vi.svg)

"Vậy góc xanh ấy là một tập mở của khu vườn," Alice nói.

Luật chỉ có thế. Gọi cả nước là $X$, khu vườn là $A$. Lấy từng tập mở $U$ của cả nước và chỉ giữ phần nằm trong vườn. Phần ấy viết là $U\cap A$, gồm những điểm vừa thuộc $U$ vừa thuộc $A$. Tất cả các phần như thế là các tập mở của khu vườn. Khu vườn cùng với danh sách này gọi là một **không gian con** của $X$, còn danh sách là **tô pô không gian con**.

Hãy nhìn một người làm vườn đứng ngay trên hàng rào, trong góc màu xanh. Khi còn ở trong cả nước, sau lưng ông là con phố. Khi chỉ còn khu vườn, sau lưng ông không có gì, đến một khoảng trống cũng không. Ông vẫn còn chỗ quanh mình, vì con phố sau hàng rào không còn thuộc thế giới của ông.

Danh sách ấy có hợp lệ không? Một tô pô phải theo ba luật: tập rỗng và cả không gian có tên trong danh sách, gộp bao nhiêu tập mở cũng được một tập mở, và phần chung của hai tập mở là một tập mở. Ta thử với một xóm nhỏ có bốn ngôi nhà 1, 2, 3, 4. Ở đó không ai phải đi tìm chỗ trống. Danh sách được cho sẵn, có sáu tập mở. Người ta dựng một hàng rào quanh các nhà 2, 3 và 4.

| Tập mở của xóm | Phần còn lại trong hàng rào |
|---|---|
| không nhà nào | không nhà nào |
| 1 | không nhà nào |
| 1, 2 | 2 |
| 3, 4 | 3, 4 |
| 1, 3, 4 | 3, 4 |
| 1, 2, 3, 4 | 2, 3, 4 |

![Hình 2. Xóm nhỏ và phần còn lại trong hàng rào. Khi còn cả xóm, một mình nhà 2 không phải là tập mở. Trong hàng rào thì phải.](figs/02-vi.svg)

Còn lại bốn tập khác nhau, và chúng theo đúng ba luật. Ở thế giới nào cũng vậy, vì cắt trước hay cắt sau thì cũng thế thôi. Gộp hai vùng rồi mới cắt, hay cắt từng vùng rồi mới gộp, trên tay ta vẫn là một mảnh ấy. Lấy phần chung của hai vùng cũng thế. Khu vườn không phải tự đặt ra luật nào.

Riêng nhà 2 thì được lợi. Khi còn cả xóm, nhà 2 chưa bao giờ được ở riêng, vì tập mở nào chứa nhà 2 cũng chứa nhà 1. Trong hàng rào không còn nhà 1, và riêng một mình nhà 2 đã là một tập mở.

## Một tập, hai lần đến phòng đăng ký

Giáo sư Abel lấy một sợi dây, ghi số 0 ở một đầu, số 1 ở đầu kia, rồi đặt một con kiến lên số 0. Các số chỉ là tên của từng chỗ, vì ở đây không ai đo đạc. Ông tô xanh sợi dây từ 0 đến $\frac12$. Điểm 0 có màu xanh, còn điểm $\frac12$ thì không. Phần màu xanh có phải là tập mở không?

Trên trục số dài vô tận thì không. Điểm 0 thuộc phần màu xanh, nhưng sát bên trái 0 là những số không thuộc, nên ở phía ấy điểm 0 hết chỗ. Có điều con kiến không sống trên trục số. Con kiến sống trên sợi dây, mà tới 0 là hết dây. Trong thế giới của con kiến, mọi thứ ở gần 0 đều màu xanh. Còn nếu muốn dùng kéo thì đây:

$$\left(-\tfrac12;\ \tfrac12\right)\cap[0;1]=\left[0;\tfrac12\right)$$

Ngoặc tròn là bỏ đầu mút, ngoặc vuông là giữ. Bên trái có một tập mở của trục số, bên phải là phần của tập ấy còn lại trên sợi dây.

![Hình 3. Ở trên, bên trái điểm 0 là những điểm không có màu xanh. Ở dưới, bên trái điểm 0 không có điểm nào cả.](figs/03-vi.svg)

Oliver thấy như thế là bất công, mà ở Topolia, gặp chuyện bất công thì người ta đến phòng đăng ký. Trước bữa trưa, cậu mang sợi dây của con kiến đến đó. Ông thư ký ngắm phần màu xanh, hà hơi vào con dấu, đóng chữ MỞ. Sau bữa trưa, cậu trở lại với đúng phần màu xanh ấy, vẽ trên trục số. Ông thư ký ngắm nghía, hà hơi vào con dấu kia, đóng chữ KHÔNG MỞ. Oliver đặt hai tờ giấy cạnh nhau trên quầy, rồi lễ phép hỏi ông muốn rút lại tờ nào.

Ông thư ký nhìn tờ này rồi nhìn tờ kia, nhìn rất lâu. Sau đó ông đi vào phòng trong, và từ trong ấy vọng ra tiếng giũa sắt.

::: {.verse}
**Con dấu có chỗ trống**

| Sáng, cậu đem sợi dây
| Đến xin dấu ở phòng.
| Ông già nheo mắt ngắm,
| Đóng chữ MỞ là xong.
|
| Trưa, sợi dây trở lại
| Trên trục số thênh thang.
| Ông ngắm đầu số 0,
| Đóng KHÔNG MỞ, rõ ràng.
|
| "Một vật sao hai dấu?
| Ông đóng nhầm mất rồi!"
| Ông gãi tai, gãi mãi,
| Vào giũa sắt một hồi.
|
| Dấu mới dài hơn trước,
| Có chỗ trống đằng sau:
| MỞ TRONG gì, người hỏi
| Phải khai mình ở đâu.
:::

![Hình 4. Hai con dấu cũ và con dấu mới. Từ nay, ai chưa điền vào chỗ trống thì chưa được đóng dấu.](figs/04-vi.svg)

"Mở" không phải là một màu mà tập hợp mang sẵn trên người. Phải có cả tập hợp lẫn thế giới chứa tập ấy thì mới nói được là mở hay không. Với con dấu mới, ông thư ký lập được một trang gọn gàng:

| Tập hợp | Mở trong trục số? | Mở trong sợi dây $[0;1]$? |
|---|---|---|
| $[0;\frac12)$ | không | có |
| $(\frac14;\frac34)$ | có | có |
| $[0;\frac12]$ | không | không, vì bên phải $\frac12$ hết chỗ |
| $[0;1]$ | không | có, vì đó là cả thế giới |

Có một trường hợp ta được phép quên con dấu. Giả sử khu vườn không có hàng rào, nghĩa là bản thân khu vườn $A$ là một tập mở của cả nước. Khi đó $U\cap A$ là phần chung của hai tập mở của cả nước, nên cũng mở trong cả nước. Các tập mở của một khu vườn như thế chính là những tập mở của cả nước nằm gọn trong vườn. Có hàng rào thì không được như vậy: góc màu xanh ở Hình 1 mở trong khu vườn mà không mở trong cả nước.

Tập đóng cũng đi qua cây kéo theo cách ấy. **Tập đóng** là phần mà một tập mở chừa ra. Vì thế các tập đóng của khu vườn là các tập đóng của cả nước, cắt theo hàng rào. **Bao đóng** của một tập, tức là tập ấy cùng với mọi điểm mà tập ấy đến gần bao nhiêu cũng được, cũng cắt y như vậy. Bao đóng của $(0;\frac12)$ trong trục số là $[0;\frac12]$. Trên sợi dây $(0;1]$ đã mất điểm 0, bao đóng là $(0;\frac12]$, vì không ai thêm vào được một điểm không có trong thế giới của mình.

## Một hạt cườm và một đám đông

Giáo sư đặt thêm một hạt cườm ở số 2 và tuyên bố: thế giới bây giờ gồm sợi dây và hạt cườm, tức là $[0;1]$ cùng với $2$. Khoảng $(1{,}5;\ 2{,}5)$ của trục số chỉ trúng mỗi hạt cườm. Vậy một mình hạt cườm là một tập mở. Sợi dây cũng thế, vì $(-0{,}5;\ 1{,}5)$ chứa trọn sợi dây mà không chạm tới hạt cườm. Trong thế giới này, sợi dây mở, và phần mà sợi dây chừa ra, là hạt cườm, cũng mở. Mỗi bên vì thế vừa mở vừa đóng. Trên cả trục số, chỉ có tập rỗng và chính trục số là vừa mở vừa đóng. Vì sao thì phải đợi chương sau.

Một thế giới toàn hạt cườm rời nhau có phải bao giờ cũng tách ra từng hạt như vậy không? Oliver tin chắc là có. Giáo sư bèn xâu những hạt cườm ở $1,\ \frac12,\ \frac13,\ \frac14$, cứ thế mãi không hết, rồi đặt hạt cuối cùng ở $0$.

![Hình 5. Ở trên, một hạt cườm đứng riêng. Ở dưới, hạt nào cũng có một lân cận cho riêng mình, trừ hạt 0: lân cận nào của 0 cũng chứa cả đám đông.](figs/05-vi.svg)

Hạt $\frac13$ có khe hở ở cả hai bên, nên một mình hạt ấy là một tập mở. Nhưng hãy lấy một lân cận bất kỳ của $0$, nhỏ đến đâu cũng được. Lân cận ấy lấn sang phải một chút, và từ một hạt nào đó trở đi, tất cả các hạt đã nằm sẵn trong đó. Chẳng hạt nào chạm vào hạt 0. Nhưng các hạt khác đến gần 0 hơn mọi khoảng cách mà bạn kể ra được, nên hạt 0 không bao giờ được ở một mình.

## Sợi dây quanh chiếc vòng

"Còn một chuyện nữa," ông Möbius nói, "chuyện này làm tôi mất một người khách." Ông thả sợi dây thành một đường lượn trên khăn trải bàn. Sợi dây có sẵn các tập mở của mình. Nhưng đường lượn cũng là một mảnh của tấm khăn, nên cứ theo cây kéo mà có các tập mở. Hai danh sách ấy khớp nhau. Nhớ lại rằng một ánh xạ là **liên tục** khi với mỗi tập mở ở nơi đến, những điểm được đưa vào đó hợp thành một tập mở ở nơi đi. Bây giờ hãy đưa một không gian vào một không gian lớn hơn bằng một ánh xạ liên tục, không cho hai điểm nào trùng chỗ. Nếu hai danh sách khớp nhau như trên tấm khăn thì ánh xạ ấy là một **phép nhúng**. Khi đó thế giới lớn chứa một bản sao đúng của thế giới nhỏ.

Rồi ông cắt bỏ điểm cuối của một sợi dây, là điểm 1, và đặt phần còn lại, $[0;1)$, đúng một vòng quanh chiếc vòng đồng. Mỗi chỗ trên vòng có đúng một điểm của sợi dây. Không điểm nào bị giật ra khỏi hàng xóm: phần dây rơi vào một tập mở của tấm khăn luôn mở trên dây, nên ánh xạ này liên tục. Trông thật vừa vặn.

Con kiến không nghĩ thế. Trên sợi dây, phần $[0;\frac14)$ là một lân cận của 0. Còn trên chiếc vòng, tập mở nào của tấm khăn chứa điểm 0 cũng chứa luôn cả một đoạn ở cuối sợi dây, có thể từ 0,95 trở đi, có thể chỉ từ 0,999 trở đi. Những điểm ấy đã đi hết vòng và tới sát 0 từ phía bên kia. Không tập mở nào cắt ra được riêng phần $[0;\frac14)$.

![Hình 6. Không điểm nào trùng chỗ, liên tục hẳn hoi, mà vẫn không phải phép nhúng. Trên sợi dây, 0 và 0,95 ở hai đầu. Trên vòng, chúng là hàng xóm.](figs/06-vi.svg)

Chiếc vòng không phải là bản sao của sợi dây ấy. Điểm thì vẫn đủ, nhưng hàng xóm đã khác. Khách mặc áo thì không đếm điểm, khách chỉ thấy chỗ nào bị cấn.

## Con đường đã đi

![Hình 7. Từ tấm bản đồ trên bàn ăn đến sợi dây quanh chiếc vòng.](figs/07-vi.svg)

Ai lập danh sách cho khu vườn? Không ai phải lập cả. Cứ lấy danh sách của cả nước mà cắt. Trong lúc mọi người tìm cái nắp đậy đĩa bơ, ông Möbius ngâm nga bài mà thợ học việc nào cũng phải thuộc ngay tuần đầu:

::: {.verse}
**Bài học đầu tiên về cây kéo**

| Kéo men hàng giậu một vòng,
| Luật ngoài phố, vẫn luật trong vườn này.
| Mở ngoài phố, cắt về đây
| Phần còn trong giậu mở ngay, rõ ràng.
| Đóng thì vẫn đóng, gọn gàng,
| Gộp, giao cũng thế, nhẹ nhàng đi qua.
| Chỉ xin nhớ hỏi cho ra:
| Mở trong vườn ấy, hay là nơi đâu?
:::

Muốn cắt một thế giới nhỏ ra khỏi thế giới lớn thì cần một cây kéo. Oliver muốn biết có làm ngược lại được không: từ hai thế giới nhỏ, làm ra một thế giới lớn. Ông Möbius rút một sợi chỉ tuột ở tay áo, rút thêm sợi nữa, rồi đặt sợi này vắt ngang sợi kia. "Thợ dệt làm thế nào nhỉ?" ông hỏi. Mà trời nóng thì chẳng ai nghĩ ra được chuyện dệt vải, nên ông đề nghị cả nhà vừa ăn kem vừa nghĩ.

## Bí mật toán học

> Cho không gian $X$ với tô pô $\mathcal T$, và $A\subseteq X$.
>
> **Tô pô không gian con:** $\mathcal T_A=\{\,U\cap A : U\in\mathcal T\,\}$. Đây là một tô pô trên $A$.
>
> **Tập đóng và bao đóng:** các tập đóng của $A$ là các tập $F\cap A$ với $F$ đóng trong $X$. Với $B\subseteq A$, bao đóng của $B$ trong $A$ là $\overline B\cap A$.
>
> **Mảnh mở:** nếu $A$ mở trong $X$, các tập mở của $A$ đúng là các tập mở của $X$ nằm trong $A$. Nếu $A$ đóng trong $X$, điều tương tự đúng với các tập đóng.
>
> **Ánh xạ vào một mảnh:** gọi $\iota:A\to X$ là phép bao hàm (còn gọi là phép nhúng chính tắc), đưa mỗi điểm về chính điểm đó. Ánh xạ $g:Z\to A$ liên tục khi và chỉ khi $\iota\circ g:Z\to X$ liên tục.
>
> **Phép nhúng:** ánh xạ $f:Z\to X$ là phép đồng phôi từ $Z$ lên không gian con $f(Z)$ của $X$.

Cách đọc các ký hiệu: $A\subseteq X$ nghĩa là mỗi điểm của $A$ là một điểm của $X$, còn $U\in\mathcal T$ nghĩa là $U$ có tên trong danh sách các tập mở. Dấu ngoặc nhọn gom mọi tập được tả bên trong. $\overline B$ là bao đóng của $B$ trong $X$. Phép đồng phôi là một song ánh, tức là ánh xạ một đối một và phủ hết không gian đích, liên tục theo cả hai chiều, nên đưa danh sách tập mở bên này khớp hẳn với danh sách bên kia. Ký hiệu $\iota\circ g$ đọc từ phải sang trái: $g$ trước, $\iota$ sau.

Dòng về ánh xạ nói rằng một cuộc dạo chơi trong vườn không có bước nhảy khi và chỉ khi cũng cuộc dạo chơi ấy, nhìn trong cả nước, không có bước nhảy. Lý do rất ngắn. Những điểm của $Z$ được $g$ đưa vào $U\cap A$ cũng chính là những điểm được đưa vào $U$, vì $g$ không bao giờ ra khỏi $A$. Từ đó suy ra $\mathcal T_A$ là danh sách ngắn nhất làm cho phép bao hàm liên tục.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Không gian con | Góc màu xanh ở lại sau nhát kéo | Cho một mảnh các tập mở của riêng mình |
| Mở trong gì? | Con dấu dài có chỗ trống | Khỏi cãi nhau vì chuyện không đâu |
| Mảnh mở | Khu vườn không có hàng rào | Biết khi nào hai danh sách trùng nhau |
| Tập đóng và bao đóng | Vẫn cây kéo ấy | Chuyển điều đã biết từ thế giới lớn sang thế giới nhỏ |
| Một điểm tự mình là tập mở | Hạt cườm ở 2, và không bao giờ là hạt ở 0 | Xem một thế giới có rời ra từng phần không |
| Phép nhúng | Sợi dây trên khăn, không phải sợi dây quanh vòng | Biết một bản sao có đúng hay không |

## Thử nghĩ xem

1. Trong xóm ở Hình 2, hàng rào chỉ quây nhà 1 và nhà 3. Bên trong hàng rào có những tập mở nào?
2. Trong vườn có một cái ao. Ta có thể cắt ngay cái ao từ bản đồ cả nước, hoặc cắt khu vườn trước rồi mới cắt cái ao. Hai cách có cho cái ao cùng những tập mở không?
3. Thế giới là khoảng $(0;2)$, không kể hai đầu mút. Trong đó $(0;1]$ có mở không? Có đóng không?

::: {.answers}
**Lời giải.** 1. Cả bốn tập: tập rỗng, 1, 3, và cả hai nhà. Tập chỉ có nhà 3 là phần còn lại của 3, 4. 2. Có. Điểm vừa thuộc $U$, vừa thuộc vườn, vừa thuộc ao cũng là điểm vừa thuộc $U$ vừa thuộc ao, vì cái ao nằm trong vườn. 3. Không mở, vì bên phải điểm 1 hết chỗ. Có đóng, vì đó là phần còn lại của tập đóng $[0;1]$ khi ta cắt theo $(0;2)$. Điểm 0 bị thiếu, nhưng điểm 0 không sống trong thế giới này.
:::

## Ghi chú lịch sử

**Ông Möbius có thật.** Người thợ may của chúng ta là nhân vật bịa, còn tên thì đi mượn. August Ferdinand Möbius sinh năm 1790 và là giáo sư ở Leipzig. Nghề của ông là thiên văn, và năm 1848 ông làm giám đốc đài thiên văn ở đó. Năm 1840 ông đặt ra một bài toán nhỏ. Một nhà vua có năm con trai để lại di chúc: phải chia vương quốc thành năm vùng, sao cho vùng nào cũng có chung biên giới với cả bốn vùng kia. Không ai chia được như vậy, nếu vùng nào cũng phải liền một mảnh. Bài toán không hề nói mỗi vùng rộng bao nhiêu. Chỉ có biên giới là đáng kể, nên câu hỏi ấy đúng là của xứ Topolia, giống như nhát kéo dọc hàng rào của chúng ta.

*Nguồn: MacTutor History of Mathematics, "August Ferdinand Möbius".*

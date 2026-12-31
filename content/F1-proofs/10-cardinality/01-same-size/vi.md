---
title: Khu nhà phụ luôn còn một phòng
form: 2
quote: "Ba mươi năm nay, chưa vị khách nào hỏi tôi căn phòng cuối cùng."
by: "Bác trực đêm, nói với một vị khách cũng không hỏi"
---

Tấm biển trên cửa hông ghi KHU NHÀ PHỤ, bên dưới là hàng chữ nhỏ hơn: LUÔN CÒN MỘT PHÒNG. Dưới nữa treo một mảnh bìa, và mảnh bìa ghi: HẾT PHÒNG.

Alice đọc tấm biển, đọc mảnh bìa, rồi đọc lại tấm biển. Oliver tuyên bố cậu không ngủ ở một nơi mà mới đứng ngoài cửa đã thấy nó tự cãi mình. Nhưng lúc ấy đã hơn chín giờ tối, trời đang mưa, mà nhà chính bên kia sân cũng kín phòng. Vả lại, mèo Euclid đã vào trước rồi, và xưa nay chưa ai dỗ được Euclid rời một gian sảnh ấm.

Sau quầy là bác trực đêm. Bác mặc áo khoác đỏ, đi dép nỉ, và nhìn ba người khách mệt lử như thể cả tối nay bác chỉ đợi có họ.

"Kín cả rồi," bác nói. "Không sót phòng nào. Ba vị lấy phòng ba giường nhé?"

Khu nhà phụ có một hành lang. Dọc bên trái là các cửa phòng đánh số 0, 1, 2, 3, ... Hành lang ấy không có điểm cuối, dù nhìn xa tít vào bóng tối cũng vậy, và cứ mỗi con số lại có một cánh cửa. Bác trực đêm ghé miệng vào chiếc ống nói bằng đồng chạy dọc tường qua mọi cửa phòng, rồi mời từng vị khách vui lòng xách sẵn va li, hễ nghe tiếng chiêng thì sang phòng mang số liền sau.

Tiếng chiêng vang lên, và tất cả cùng bước ra một lúc. Tiếng dép lẹp xẹp một hồi, tiếng cửa đóng một hồi. Rồi tất cả im ắng, và phòng 0, ngay trước mặt quầy, mở cửa đón khách, đèn đã thắp sẵn.

![Hình 1. Cánh cửa đầu tiên của khu nhà phụ, ngay sau lời mời. Hành lang còn kéo dài về bên phải.](figs/01-vi.svg)

## Ai mất giường?

Oliver thừa biết những chuyện như thế kết thúc ra sao. Cả ghế băng ngồi dịch vào cho thêm một người thì ở đầu kia thế nào cũng có người rơi xuống đất. Cậu bèn cầm đèn đi tìm người xấu số ấy. Cậu gõ hết cửa này đến cửa khác. Phòng nào cũng có người đang dỡ hành lý, mặt hơi cau có, nhưng ai cũng có chỗ ngủ. Một giờ sau cậu quay về, và đầu kia của hành lang cậu cũng không tìm thấy nốt.

"Cậu lo cho vị khách nào thế?" bác trực đêm hỏi.

Câu hỏi ấy không ngớ ngẩn chút nào. Nếu có ai mất giường thì đó phải là một vị khách cụ thể, và vị nào cũng vừa bước ra từ một phòng có số. Cứ lấy bà khách ở phòng 57. Bà sang phòng 58, và đúng lúc ấy người ở phòng 58 sang phòng 59. Với số nào cũng lập luận được y như thế:

| Khách ở phòng | sang phòng | phòng ấy trống, vì khách cũ đã sang phòng |
|---:|---:|---:|
| 0 | 1 | 2 |
| 1 | 2 | 3 |
| 57 | 58 | 59 |
| $n$ | $n+1$ | $n+2$ |

Ghế băng có người ngồi cuối, và người ngồi cuối bị rơi. Hành lang này không có vị khách cuối cùng. Oliver đã mất cả giờ đồng hồ đi tìm một người không tồn tại.

![Hình 2. Trên ghế băng năm chỗ, có người bị rơi. Trong hành lang không có điểm cuối, ai cũng có cửa kế tiếp.](figs/02-vi.svg)

## Những chiếc tách không cần đếm

Trong lúc chờ súp, bác trực đêm bưng ra một khay tách. Alice để ý thấy đĩa nào cũng có một chiếc tách. Không đĩa nào trống, không đĩa nào phải đỡ hai tách, cũng không tách nào nằm chỏng chơ trên khay. Vậy là có bao nhiêu đĩa thì có bấy nhiêu tách, và cô bé biết chắc điều đó dù chưa biết là bao nhiêu.

Cả buổi tối hôm nay chỉ xoay quanh ý ấy. Muốn so sánh hai nhóm đồ vật, ta không cần con số nào. Ta cần một **phép ghép cặp**: mỗi vật bên này có đúng một bạn cặp ở bên kia, và không bên nào còn thừa ai. Nếu có một phép ghép cặp, ta nói hai nhóm **cùng cỡ**. Chương 5 gọi quy tắc ấy là song ánh. Còn một cách ghép để hai vật phải chung bạn, hay để thừa ra ai đó, thì chưa phải là phép ghép cặp.

![Hình 3. Hai cách ghép. Bên trái, mỗi vật có đúng một bạn cặp, đó là một phép ghép cặp. Bên phải, một đĩa đỡ hai tách, một đĩa để trống, nên chưa phải phép ghép cặp.](figs/03-vi.svg)

Đếm chỉ là một trường hợp riêng. Đếm được bảy chiếc thìa tức là đã ghép những chiếc thìa với các số từ 1 đến 7. Nhưng ghép cặp còn làm được cả ở nơi đếm mãi không xong, và đó đúng là thứ bác trực đêm đang cần. Bác lấy trong ngăn kéo ra một tờ hóa đơn chưa trả, nằm đó đã ba mươi năm. Người thợ xây khu nhà phụ viết: *Tiền công làm khu nhà phụ rộng hơn nhà chính một phòng. Một phòng thêm, 40 curon.* Nhà chính cũng có một phòng cho mỗi số 0, 1, 2, 3, ... Từ bấy đến nay bác vẫn đi tìm căn phòng thêm ấy.

Người thợ xây còn kèm theo một chứng minh. Ông ta ghép phòng 0 của nhà chính với phòng 1 của khu nhà phụ, phòng 1 với phòng 2, cứ như vậy. Phòng nào của nhà chính cũng có bạn cặp, còn phòng 0 của khu nhà phụ thì không. Ông ta kết luận: khu nhà phụ rộng hơn một phòng.

Ông ta có lý không? Hãy nhìn kỹ cách ghép ấy trước khi đọc tiếp.

Alice thử vài cách ghép khác, và tờ hóa đơn bắt đầu lung lay.

| Nhà chính | Khu nhà phụ | Không có bạn cặp |
|---|---|---|
| phòng $n$ | phòng $n+1$ | phòng 0 của khu nhà phụ |
| phòng $n$ | phòng $n$ | không phòng nào |
| phòng $n+1$ | phòng $n$ | phòng 0 của nhà chính |

Theo hàng đầu, khu nhà phụ rộng hơn. Theo hàng cuối, cũng với lý lẽ y hệt, nhà chính lại rộng hơn. Vậy trong một ngôi nhà vô tận, một cách ghép để thừa phòng chưa chứng minh được rằng hai bên khác cỡ. Nó chỉ cho thấy nhà này xếp vừa vào nhà kia. Điều cần hỏi là có cách ghép *nào đó* không để thừa phòng nào hay không, vì đó mới là phép ghép cặp. Hàng giữa là một cách như thế, và một cách là đủ. Hai ngôi nhà cùng cỡ. Bác trực đêm nắn nót viết ngang tờ hóa đơn: *Cùng cỡ. Không trả.*

Với những chiếc tách thì không có cái bẫy này. Hôm nay thừa một tách, ngày mai xếp kiểu gì cũng vẫn thừa một tách. Điều đó cũng cần có lý do, và Truyện 10.2 sẽ nói rõ.

Vậy là các phòng 1, 2, 3, ... chỉ là một phần của các phòng 0, 1, 2, 3, ..., thế mà phần ấy cùng cỡ với toàn bộ. Từ bé ta đã được dạy rằng một phần thì nhỏ hơn toàn bộ. Ta học câu ấy từ những chiếc bánh, mà bánh thì hữu hạn.

## Chiếc xe có ghế cho mọi con số

Mười giờ, một chiếc xe khách đỗ lại trong sân. Trên xe có ghế số 0, 1, 2, 3, ..., mỗi con số một ghế, và ghế nào cũng có một người đang muốn thuê phòng.

Oliver đã đứng sẵn bên ống nói. Mọi người dịch sang một phòng, một người trên xe được đi ngủ, rồi mọi người lại dịch tiếp! Bác trực đêm lắc đầu. Nếu vậy, cứ thêm một người xuống xe là mỗi vị khách lại phải dọn đi một lần, và họ sẽ kéo va li dọc hành lang đến muôn đời. Một quy tắc tốt chỉ bắt mỗi người dọn một lần.

Thế nên bác mời khách ở phòng $n$ sang phòng $2n$. Khách phòng 3 sang phòng 6, khách phòng 500 sang phòng 1000. Hai vị khách khác nhau không bao giờ đụng nhau, vì hai số khác nhau thì nhân đôi lên vẫn khác nhau. Bây giờ khách cũ đều ở phòng số chẵn, còn mọi phòng số lẻ đều trống. Người ngồi ghế $n$ nhận phòng $2n+1$. Súp chưa kịp nguội mà trên xe đã không còn ai.

![Hình 4. Khách cũ ở các phòng chẵn, khách đi xe ở các phòng lẻ. Khách phòng 3 nay ở phòng 6, người ngồi ghế 3 ở phòng 7.](figs/04-vi.svg)

Vậy các số chẵn cũng nhiều bằng tất cả các số 0, 1, 2, 3, ... Phép ghép cặp là quy tắc $n\mapsto2n$, và dấu mũi tên đọc là "ứng với". Nhân tiện, không phải ai cũng phải dọn. Hai lần 0 vẫn là 0, nên ba vị khách mới của phòng 0 cứ việc ngồi ăn nốt bát súp.

::: {.verse}
**Lời trong ống nói**

| Xe khuya đưa khách tới nơi,
| Cho tôi xin phép quấy đôi ba lời:
| Số phòng nhân với hai thôi,
| Ra bao nhiêu, xách đồ rời đến liền.
|
| Phòng ba sang sáu nằm yên,
| Người phòng số sáu đã lên mười hai.
| Giờ thì phòng lẻ chẳng ai,
| Đèn chong, nệm ấm, mời ngài xuống xe.
|
| Riêng phòng đầu hãy lắng nghe,
| Nhân đôi vẫn thế, chẳng hề phải đi.
:::

## Căn hầm và ngọn đèn

Khuya hơn một chút, bác trực đêm đi tuần. Khu nhà phụ còn có một tầng hầm, và các phòng dưới đó mang số −1, −2, −3, ..., vì cầu thang đi xuống. Nếu đi hết hành lang tầng trên rồi mới xuống hầm thì chẳng bao giờ bác tới được hầm. Cho nên bác đi qua đi lại:

| Chặng | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Phòng | 0 | −1 | 1 | −2 | 2 | −3 | 3 |

Phòng 57 là chặng 114, tức hai lần 57. Phòng −57 là chặng ngay trước đó, chặng 113. Phòng nào cũng có chặng của nó, chặng nào cũng có phòng của nó. Vậy các số nguyên, tính cả số âm, cũng chỉ nhiều bằng các số 0, 1, 2, 3, ...

Với những thứ không đứng thành dãy, như các điểm của một đường thẳng, thì sao? Giáo sư Abel từ nãy vẫn chưa nói gì. Ông cầm một chiếc bát thủy tinh tròn, giữ cách sàn gỗ chừng một ngón tay, rồi treo ngọn đèn của bác trực đêm vào chính giữa miệng bát. Trong hình vẽ, chiếc bát là một nửa đường tròn đứng trên một đường thẳng, còn ngọn đèn ở ngay tâm. Mỗi tia sáng đi qua một điểm của nửa đường tròn và gặp đường thẳng tại một điểm. Đường thẳng cũng không thừa điểm nào: từ một điểm bất kỳ trên đó, kẻ đoạn thẳng tới ngọn đèn, đoạn này cắt nửa đường tròn đúng một lần.

![Hình 5. Ngọn đèn ghép các điểm của nửa đường tròn với các điểm của cả đường thẳng. Hai đầu mút trên miệng bát không tính, vì tia sáng qua đó không bao giờ chạm xuống sàn. Tia nét đứt gặp đường thẳng ở ngoài hình.](figs/05-vi.svg)

Vậy nửa đường tròn bỏ đi hai đầu mút có nhiều điểm bằng một đường thẳng kéo dài vô tận. Mà một thanh thẳng dài bằng cánh tay thì uốn được thành nửa đường tròn. Thế là có hai phép ghép: từ thanh thẳng sang chiếc bát, rồi từ chiếc bát xuống sàn. Làm liền nhau, chúng thành một phép ghép duy nhất, cho nên thanh thẳng bỏ hai đầu mút cũng có nhiều điểm bằng cả đường thẳng.

Nãy giờ ta đã dùng ba quy tắc nhỏ. Nhóm nào cũng cùng cỡ với chính nó, vì mỗi vật có thể làm bạn cặp của chính mình. Phép ghép nào cũng đọc ngược lại được: tách vừa khớp với đĩa thì đĩa cũng vừa khớp với tách. Và hai phép ghép cặp làm liền nhau lại thành một phép ghép cặp: mỗi tách có một đĩa riêng, mỗi đĩa có một chiếc thìa riêng, thế thì mỗi tách có một chiếc thìa riêng. Chương 6 gọi quan hệ có ba quy tắc ấy là quan hệ tương đương, và nó chia mọi thứ ra thành từng lớp. Nhà chính, khu nhà phụ, các số chẵn và các số nguyên đều ngồi chung một lớp.

## Con đường đã đi

![Hình 6. Cái gì dựa trên cái gì. Phép ghép cặp có trước, chữ "cùng cỡ" có sau.](figs/06-vi.svg)

Bác trực đêm ghi tên ba vị khách mới vào sổ, thổi tắt đèn, rồi ngâm nga vài câu, như người ta vẫn làm khi vừa xong một món nợ:

::: {.verse}
**Cùng cỡ**

| Tách kia chẳng đếm làm chi,
| Đĩa nào tách nấy, tức thì bằng nhau.
| Ghép sai thì ghép lại sau,
| Một lần khớp hết là câu trả lời.
|
| Hành lang dài mãi không thôi,
| Ai sang phòng cạnh cũng rồi ngủ yên.
| Phòng đầu bớt khỏi một bên,
| Hai bên ghép lại vẫn liền từng đôi.
:::

Cạnh cửa ra vào có một giá cắm ô mười hai lỗ, và lỗ nào cũng đã cắm một chiếc. Giá ô cũng kín, chẳng khác gì khu nhà phụ. Alice nhìn chiếc ô thứ mười ba, chiếc ô của chính cô, đang nhỏ nước xuống chân cô. Sao không cho cả giá ô dịch sang một lỗ?

## Bí mật toán học

> **Cùng lực lượng.** Hai tập hợp $A$ và $B$ cùng lực lượng (trong truyện gọi là cùng cỡ) nếu có một **song ánh** từ $A$ đến $B$: mỗi phần tử của $A$ có đúng một bạn cặp trong $B$, và mỗi phần tử của $B$ là bạn cặp của đúng một phần tử của $A$. Ta viết $A\approx B$.
>
> **Một phép ghép cặp là đủ.** Một cách ghép để thừa ra chưa chứng minh được rằng hai tập hợp khác lực lượng. Cách ghép khác vẫn có thể là một phép ghép cặp.
>
> **Một tập hợp vô hạn có thể cùng lực lượng với một phần của nó.** Với các số $0,1,2,3,\dots$, hai quy tắc $n\mapsto n+1$ và $n\mapsto2n$ cho thấy điều đó.
>
> **Cùng lực lượng là một quan hệ tương đương.** $A\approx A$. Từ $A\approx B$ suy ra $B\approx A$. Từ $A\approx B$ và $B\approx C$ suy ra $A\approx C$.

Ở đây, dấu $\approx$ đọc là "cùng lực lượng với". Đặt giữa hai số thì nó có nghĩa là "xấp xỉ bằng", và đó là chuyện khác. Tập hợp các số $0,1,2,3,\dots$ viết là $\mathbb N$, gọi là tập hợp các số tự nhiên. Tập hợp các số nguyên viết là $\mathbb Z$. Chuyến đi tuần của bác trực đêm có công thức:

$$z(n)=\begin{cases}\dfrac n2&\text{nếu }n\text{ chẵn}\\[4pt]-\dfrac{n+1}2&\text{nếu }n\text{ lẻ}\end{cases}$$

Đi ngược lại thì thấy mỗi số nguyên có đúng một chặng: phòng $k\ge0$ là chặng $2k$, phòng $k<0$ là chặng $-2k-1$. Với các điểm trên đường thẳng cũng có một công thức không cần đèn. Quy tắc $t\mapsto t/(1+|t|)$ đưa cả đường thẳng vào khoảng ngắn từ $-1$ đến $1$. Ở đây $|t|$ là $t$ bỏ dấu trừ, nên $3$ thành $\frac34$, còn $-3$ thành $-\frac34$. Chiều ngược lại là $s\mapsto s/(1-|s|)$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ghép cặp | Mỗi đĩa một chiếc tách | So sánh mà không cần đếm |
| Cùng lực lượng | Có một phép ghép cặp | Một cách nói chung cho nhóm hữu hạn và nhóm vô hạn |
| Cách ghép để thừa | Tờ hóa đơn của người thợ xây | Chưa chứng minh được rằng hai bên khác lực lượng |
| Một phần và toàn bộ | Nhà kín phòng vẫn nhận thêm khách | Nhắc rằng quy tắc của cái hữu hạn có thể sai ở đây |
| Quan hệ tương đương | Thanh thẳng sang bát, bát xuống sàn | Tạo phép ghép mới từ những phép ghép cũ |

## Thử nghĩ xem

1. Khu nhà phụ đang kín phòng thì một chiếc xe nữa chở 5 người tới. Bác trực đêm nói gì vào ống, và những phòng nào sẽ trống?
2. Chứng tỏ rằng các số lẻ $1,3,5,7,\dots$ cùng cỡ với các số $0,1,2,3,\dots$
3. Bác trực đêm đến phòng −10 ở chặng thứ mấy? Chặng 20 là phòng nào?
4. Tìm một quy tắc ghép các điểm nằm giữa 0 và 1 với các điểm nằm giữa 3 và 5.
5. Oliver ghép $n$ với $3n$, với $n=0,1,2,\dots$, và thấy còn thừa rất nhiều số. Cậu đã chứng minh được rằng tập hợp các số ấy lớn hơn chính nó chưa?

::: {.answers}
**Lời giải.** 1. "Xin quý khách dịch sang 5 phòng." Khách ở phòng $n$ sang phòng $n+5$, và các phòng từ 0 đến 4 trống. 2. Ghép $n$ với $2n+1$. Hai số khác nhau có hai bạn cặp khác nhau, và số lẻ $m$ là bạn cặp của $(m-1)/2$. 3. Phòng −10 là chặng $2\cdot10-1=19$. Chặng 20 là phòng 10. 4. Chẳng hạn $x\mapsto2x+3$. Chiều ngược lại là $y\mapsto(y-3)/2$. 5. Chưa. Cậu mới cho thấy có một cách ghép để thừa. Ghép $n$ với chính $n$ thì không thừa số nào.
:::

## Ghi chú lịch sử

**Khách sạn ở Göttingen.** Khách sạn không có phòng cuối cùng là chuyện của nhà toán học David Hilbert. Ông kể nó trong một bài giảng ở Göttingen, học kỳ mùa đông từ năm 1924 sang năm 1925. Theo bản ghi của người trợ lý Lothar Nordheim, một vị khách mới có phòng nhờ mọi người dịch sang một phòng, rồi vô hạn vị khách mới có phòng nhờ mọi người sang phòng mang số gấp đôi. Hilbert không cho in câu chuyện này. Nhiều người biết đến nó qua một cuốn sách phổ thông của nhà vật lý George Gamow, ra năm 1947.

*Nguồn: H. Kragh, "The True (?) Story of Hilbert's Infinite Hotel", arXiv 1403.0059.*

**Galileo và các số chính phương.** Trước đó rất lâu, Galileo đã nhận ra rằng mỗi số nguyên dương đều ghép được với bình phương của nó, dù phần lớn các số không phải là số chính phương. Ông kết luận rằng những chữ "bằng", "lớn hơn", "nhỏ hơn" không hợp với những thứ vô hạn.

*Nguồn: MacTutor History of Mathematics, "Infinity".*

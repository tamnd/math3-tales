---
title: Triển lãm những thành phố trục trặc
form: 2
quote: "Xin đừng sờ vào hiện vật. Hiện vật này không có, và chúng tôi chứng minh được."
by: "Biển đặt trên một cái bệ trống"
---

Vé vào cửa giá một xu, và người khách đầu tiên vừa vào đã đòi lại đồng xu của mình.

Ông Edmund đã bày mười hai thành phố lên mười hai cái bệ trong phòng chia thư, bệ nào cũng có dây đỏ chắn quanh. Rồi ông tìm thấy bốn cái bệ nữa dưới hầm. Ông lau bụi, chăng dây cho cả bốn, và không đặt gì lên đó hết.

::: {.verse}
**Cái bệ trống**

| Một xu mua vé vào xem,
| Bệ này trống hoác, lại thêm dây rào?
| Thưa bà, xin hãy nhìn vào:
| Thứ không có được, chỗ nào cũng không.
|
| Chuột không gặm, trộm không mong,
| Mỗi hôm lau bụi, sạch bong cả ngày.
| Thành nào rồi cũng đổi thay,
| Bà sang năm ghé, bệ này vẫn nguyên.
:::

Bà khách ngồi xuống trước cái bệ trống, khoanh tay, bảo rằng bà sẽ ngồi đó đến khi có người giải thích. Ông Edmund đành bắt đầu từ mười hai bệ kia.

## Mười hai thành phố sau sợi dây

Mỗi thành phố có một tấm thẻ. Dòng đầu ghi bậc cao nhất mà nơi ấy leo tới trên chiếc thang: $T_0$, $T_1$, Hausdorff, chính quy, chuẩn tắc. Ghi một bậc là đủ, vì bậc trên bao gồm mọi bậc dưới. Sau đó là năm câu hỏi. Nhà nào cũng có một danh sách đếm được các khu mở của riêng mình không (đếm được thứ nhất)? Cả thành phố có chung một cuốn danh bạ, tức là một cơ sở đếm được, không (đếm được thứ hai)? Có một danh sách người đại diện sao cho khu mở nào không rỗng cũng có một người không (khả ly)? Đèn mắc kiểu gì đi nữa, giữ lại một danh sách đếm được có đủ sáng không (Lindelöf)? Và giữ lại hữu hạn ngọn có đủ sáng không (compact)? Bạn chưa cần đọc hết cái bảng. Khẳng định đầu tiên ở dưới chỉ cần đến hàng số 6.

| Số | Thành phố | Bậc cao nhất | Thứ nhất | Thứ hai | Khả ly | Lindelöf | Compact |
|---:|---|---|---|---|---|---|---|
| 1 | Phố Sương Mù | dưới chân thang | có | có | có | có | có |
| 2 | Phố Sương Mù với một tấm biển | $T_0$ | có | có | có | có | có |
| 3 | Vùng ngoại ô | $T_1$ | có | có | có | có | có |
| 4 | Topolia Thượng | $T_1$ | không | không | không | có | không |
| 5 | Con phố có ông thổi kèn | Hausdorff | có | có | có | có | không |
| 6 | Hai chiếc đồng hồ | chính quy | có | không | có | không | không |
| 7 | Khung giờ của một chiếc đồng hồ | chuẩn tắc | có | không | có | có | không |
| 8 | Phố Dài | chuẩn tắc | có | có | có | có | không |
| 9 | Con phố từ $0$ đến $1$, tính cả hai đầu | chuẩn tắc | có | có | có | có | có |
| 10 | Xóm Ẩn Sĩ | chuẩn tắc | có | không | không | không | không |
| 11 | Hàng người vô tận | chuẩn tắc | có | không | không | không | không |
| 12 | Hàng người có ông cuối | chuẩn tắc | không | không | không | có | có |

Mười một nơi bạn đã gặp trong chương này. Chỉ số 9 là mới: đó là một khúc của phố Dài. Vì sao nó compact, cuối truyện bạn sẽ thấy, khi ta đi từ ngọn đèn này sang ngọn đèn khác trong một thành phố khác. Hàng người ở đây là hàng mà trước mặt mỗi người chỉ có nhiều nhất một danh sách người, còn cả hàng thì không danh sách nào ghi hết. Số 3 là compact, vì một ngọn đèn bất kỳ ở đó chỉ để lại hữu hạn nhà trong bóng tối. Ở số 4, một ngọn đèn để lại cả một danh sách người trong bóng tối, nên một danh sách đèn thì đủ, còn hữu hạn ngọn thì có khi thiếu.

Đừng ai học thuộc cái bảng này. Nó là một dụng cụ, và làm được ba việc.

## Đánh đổ một khẳng định

Oliver đi dọc hàng dây và phát biểu. Theo cậu, nơi nào có danh sách người đại diện thì cũng chỉ cần một danh sách đèn. Alice dò theo cột "Khả ly", tìm một chữ "có" đi với chữ "không" ở cột "Lindelöf". Số 6 đúng như thế, vậy là khẳng định đổ. Một hàng là đủ, dù mười một hàng kia có thuận đến đâu.

| Khẳng định | Tìm một hàng có | Đổ vì |
|---|---|---|
| Khả ly thì Lindelöf | khả ly có, Lindelöf không | số 6, hai chiếc đồng hồ |
| Lindelöf thì khả ly | Lindelöf có, khả ly không | số 4 hoặc 12 |
| Đếm được thứ nhất, khả ly và Lindelöf thì đếm được thứ hai | ba cột ấy có, thứ hai không | số 7, các khung giờ |
| Compact thì Hausdorff | compact có, bậc $T_1$ trở xuống | số 1, 2 hoặc 3 |
| Compact và Hausdorff thì chuẩn tắc | compact có, bậc Hausdorff hoặc chính quy | không nơi nào |

Dòng cuối là chuyện khác. Trong phòng không thành phố nào phản đối khẳng định ấy. Nhưng mười hai thành phố đâu phải là mọi thành phố, nên chúng im lặng thì cũng chưa chứng minh được gì. Khẳng định này đúng là nhờ Bernard đã lấy một thành phố compact Hausdorff bất kỳ, gập hai lượt, và hàng rào hiện ra. Một ví dụ đủ làm đổ một khẳng định, còn muốn nó đứng được thì phải có lý do.

![Hình 1. Phải làm gì với một khẳng định kiểu "ai có A thì có B". Bên trái, một thành phố là xong. Bên phải, một chứng minh là xong. Chưa có cả hai thì câu hỏi còn để ngỏ.](figs/01-vi.svg)

Giáo sư Abel ngại cúi, nên nhờ Alice lấy phấn vẽ ba vòng tròn lên sàn: một vòng cho đếm được thứ nhất, một vòng cho khả ly, một vòng cho Lindelöf. Người của ông Edmund khiêng từng cái bệ vào đúng chỗ. Nơi nào có một cuốn danh bạ chung thì lên tấm thảm tròn ở giữa, vì có cơ sở đếm được là có cả ba thứ kia.

![Hình 2. Mười hai thành phố trong ba vòng tròn. Tấm thảm ở giữa dành cho những nơi thỏa tiên đề đếm được thứ hai. Số 7 đứng trong cả ba vòng mà ở ngoài thảm. Có những ô không có ai.](figs/02-vi.svg)

Oliver để ý thấy trên sàn có mấy ô trống, và ghi lại.

## Những lá thư quên ký tên

Trong phòng Thư Thất Lạc có ba lá thư của ba nơi quên đề tên người gửi. Đây là việc thứ hai mà cái bảng làm được.

Thư thứ nhất viết: *Chúng tôi compact, nhưng trong chúng tôi có một người không có danh sách.* Những nơi compact là số 1, 2, 3, 9 và 12, và riêng số 12 ghi "không" ở cột "Thứ nhất". Người viết chính là ông cuối hàng. Cứ giả sử ông có một danh sách các khu mở quanh mình. Mỗi khu kéo về phía trước tới một người nào đó. Không danh sách người nào đi được tới cuối cái hàng này, nên có một người đứng sau tất cả những người ấy mà vẫn đứng trước ông cuối. Bây giờ hãy lấy khu gồm mọi người đứng sau người này. Khu nào trong danh sách cũng kéo lên phía trước xa hơn thế, nên không khu nào nằm trọn trong đó. Lẽ ra phải có một khu như vậy, thành thử danh sách ấy không dùng được.

Thư thứ hai viết: *Hai người bất kỳ trong chúng tôi đều tách được khỏi nhau, nhưng có một người không tách được khỏi một đám đông, mà đám ấy là tập đóng.* Vậy là nơi đứng ở bậc Hausdorff và không cao hơn: số 5. Vừa đọc, ông Edmund vừa như nghe thấy tiếng kèn trombone.

Thư thứ ba viết: *Ai trong chúng tôi cũng có danh sách riêng, nhưng chúng tôi không có danh sách người đại diện.* Số 10 hợp, mà số 11 cũng hợp. Thẻ của xóm Ẩn Sĩ và thẻ của hàng người vô tận giống nhau từ chữ đầu đến chữ cuối.

![Hình 3. Mỗi câu trả lời gạch đi vài nơi. Hai lá thư đầu còn lại một nơi, lá thứ ba còn lại hai.](figs/03-vi.svg)

"Thế thì hai nơi ấy là một," Oliver nói. Nhưng cùng thẻ chưa chắc đã cùng thành phố. Alice viết thư hỏi lại một câu không có trên thẻ: *Có phải mỗi người trong các vị, một mình thôi, đã là một khu mở không?* Ở xóm Ẩn Sĩ thì phải. Còn trong hàng có một người đứng ngay sau cả đám gồm người thứ nhất, thứ hai, thứ ba và cứ thế mãi. Không ai đứng sát ngay trước mặt người ấy, nên khu mở nào quanh người ấy cũng có thêm người khác. Khi cái bảng không phân biệt được hai nơi, ta cần thêm một cột mới.

## Cái gì đứng trên bệ trống

Bà khách đã đợi được một tiếng. Sáu mức trên thang và năm câu hỏi có hay không làm thành $6\cdot 2^5=192$ tấm thẻ khác nhau. Trong phòng có mười một loại, vì hai nơi dùng chung một thẻ. Những thẻ còn lại chỉ là chưa tìm được thôi ư? Ông Edmund dẫn bà đến bốn cái bệ trống và mời bà đọc biển.

![Hình 4. Bốn cái bệ trống. Dưới mỗi bệ là lý do vì sao sẽ không bao giờ có gì đứng ở đó.](figs/04-vi.svg)

Bệ trống mà có lý do thì gọi là một **định lý**. Đó không phải là chỗ thiếu của bộ sưu tập. Ai gửi thư nói rằng mình có một thành phố compact Hausdorff thiếu một hàng rào nào đó, ta trả lời được ngay mà không cần mở bưu kiện. Bốn tấm biển cộng lại cấm $123$ trong số $192$ thẻ. Với $69$ thẻ còn lại, chúng không cấm gì, và ở đó phải đi tìm: tìm một thành phố, hoặc tìm một lý do khác. Đây là việc thứ ba của cái bảng: trước khi bỏ ra mấy năm tìm một ví dụ, hãy hỏi xem bệ của nó có nằm trong số này không.

Bà khách đọc bốn tấm biển, đọc lại lần nữa, rồi mua thêm một vé.

## Giải thưởng của Oliver

Oliver đã tìm ra một khẳng định mà trong phòng chưa nơi nào làm đổ. Những nơi compact mà nhà nào cũng có danh sách riêng là 1, 2, 3 và 9, và cả bốn đều có một cuốn danh bạ chung. Cậu bèn dán một tờ thông báo: *Compact và đếm được thứ nhất thì đếm được thứ hai. Ai chỉ ra được điều ngược lại, xin tặng một lọ mứt cam.*

Hỏi cả mười hai thành phố, không nơi nào phản đối. Tờ thông báo treo ở đó chín ngày. Sang ngày thứ mười, bác đưa thư mang đến một bưu kiện buộc dây.

Trong bưu kiện là một cuốn từ điển, và trong từ điển là một thành phố. Địa chỉ mỗi nhà gồm hai chữ cái $(s,t)$, có điều chữ cái ở đây là mọi số thực từ $0$ đến $1$. Các nhà xếp theo thứ tự từ điển: so $s$ trước, chỉ khi hai số ấy bằng nhau mới so đến $t$. Như thế, với mỗi số $s$ có một con phố đi từ $(s;\ 0)$ lên đến $(s;\ 1)$, và sau đầu phố ấy là phố của mọi số lớn hơn. Khu là mở khi nhà nào trong khu cũng nằm giữa một đoạn từ điển thuộc trọn khu ấy.

![Hình 5. Thành phố từ điển. Bên trái là thứ tự: đi hết một phố rồi sang các phố ở phía phải. Bên phải là một khu mở quanh đầu trên của một phố: đoạn cuối của phố này, rồi mọi phố tiếp theo (hình chỉ vẽ ba phố), và dừng ngay trước đầu dưới của một phố khác.](figs/05-vi.svg)

Nơi này là compact. Hãy đi từ ngôi nhà đầu tiên và hỏi xem hữu hạn ngọn đèn soi cho ta đi được đến đâu. Các số không có lỗ hổng, nên các địa chỉ cũng không: nếu ta không tới được nhà cuối cùng thì có một chỗ đầu tiên mà ta không vượt qua được. Nhưng chỗ ấy cũng có một ngọn đèn chiếu tới, soi cả một đoạn ở trước nó, và thêm ngọn này nữa là ta vượt qua được. Nhà nào cũng có danh sách riêng. Ở giữa phố, hãy lấy những đoạn đi lên $\frac1n$ và đi xuống $\frac1n$. Ở đầu trên $(s;\ 1)$, hãy lấy đoạn cuối dài $\frac1n$ của phố rồi đi tiếp đến ngay trước phố của số $s+\frac1n$. Ở đầu dưới thì làm ngược lại. Nhưng mỗi con phố bỏ đi hai đầu là một khu mở, hai khu như thế không gặp nhau, và mỗi số thực từ $0$ đến $1$ có một khu. Khu nào cũng cần người đại diện của mình. Không danh sách nào ghi hết ngần ấy người, nên nơi này không khả ly, và cũng không thể có cuốn danh bạ chung.

Giữa hai nhà bất kỳ luôn có nhà thứ ba, và ta cắt cuốn từ điển ở đó. Vậy hai nhà bất kỳ đều tách được khỏi nhau, mà với một nơi compact thì thế là đủ lên bậc cao nhất. Vậy thẻ số 13 ghi: chuẩn tắc, có, không, không, có, có. Người ta khiêng nó vào một ô còn trống, ô nằm trong vòng đếm được thứ nhất và vòng Lindelöf mà ở ngoài vòng thứ ba (trong Hình 2, phía dưới bên trái). Bưu kiện không đề tên người gửi, nên lọ mứt về tay bác đưa thư.

## Con đường đã đi

![Hình 6. Con đường của truyện này. Cái bảng làm được ba việc, còn việc thứ tư thì không.](figs/06-vi.svg)

| Bạn muốn biết | Hãy làm | Khi nào được dừng |
|---|---|---|
| Có $A$ thì có $B$ không? | Tìm một hàng có $A$ mà không có $B$ | Gặp hàng đầu tiên như thế: câu trả lời là không |
| Không có hàng nào như thế. Vậy là có chăng? | Tìm một chứng minh | Khi có chứng minh, chứ không phải khi hết bảng |
| Đây là nơi nào trong bảng? | Mỗi câu trả lời gạch đi vài hàng | Khi chỉ còn một hàng |
| Có nơi nào mang tấm thẻ này không? | So tấm thẻ với các bệ trống | Khi có một định lý cấm nó |

::: {.verse}
**Giải thưởng của Oliver**

| Mười hai nơi gật đầu,
| Cậu reo: thế là xong.
| Nơi thứ mười ba đến
| Lắc đầu: tôi thì không.
|
| Trăm nơi gật, gật nữa,
| Định lý vẫn chưa thành.
| Muốn phá, tìm một nơi.
| Muốn chắc, hỏi ngọn ngành.
:::

Buổi tối, trong lúc ông Edmund đếm những đồng xu, Alice đứng trước bệ số 2. Nơi này có vỏn vẹn hai nhà và ba khu mở. Bé như nó chỉ có thêm phố Sương Mù chưa treo biển, thế mà số 2 cũng làm đổ được một khẳng định, chẳng kém gì những thành phố lớn. Một nơi như thế thì chẳng cần đến căn hầm nào để dựng. Với ba ngôi nhà và một cây bút chì, ta leo được đến bậc nào của chiếc thang?

## Bí mật toán học

> **Định lý.** Cho $X$ là một không gian tô pô.
>
> 1. Nếu $X$ thỏa tiên đề đếm được thứ hai thì $X$ thỏa tiên đề đếm được thứ nhất, khả ly và Lindelöf.
>
> 2. Nếu $X$ compact thì $X$ là Lindelöf.
>
> 3. Nếu $X$ compact và Hausdorff thì $X$ chuẩn tắc.
>
> 4. Nếu $X$ chính quy và Lindelöf thì $X$ chuẩn tắc.
>
> Không mệnh đề nào trong bốn mệnh đề này đảo lại được.
>
> **Quy tắc về ví dụ.** Một không gian có $A$ mà không có $B$ cho thấy từ $A$ không suy ra $B$. Bao nhiêu không gian có cả $A$ lẫn $B$ cũng không cho thấy từ $A$ suy ra $B$, trừ khi đó là tất cả các không gian có $A$.

Cách đọc các ký hiệu: "đảo lại" nghĩa là đi từ kết luận về giả thiết. Với mệnh đề 1, các khung giờ cho thấy không đảo lại được. Với 2 và 3 thì đó là phố Dài, với 4 là xóm Ẩn Sĩ.

Theo cách gọi của cuốn Handbook, số 1 là không gian hai điểm với tô pô thô, 2 là không gian Sierpiński, 3 là tô pô phần bù hữu hạn trên $1,2,3,\ldots$, 4 là tô pô phần bù đếm được trên $\mathbb R$, 5 là đường thẳng $K$, 6 là mặt phẳng Sorgenfrey, 7 là đường thẳng Sorgenfrey, 8 là đường thẳng $\mathbb R$, 9 là đoạn $[0,1]$, 10 là một không gian rời rạc không đếm được, 11 là $[0,\omega_1)$, tức hàng sắp thứ tự tốt gồm mọi chỗ đếm được, 12 là $[0,\omega_1]$, có thêm chỗ $\omega_1$ đứng sau tất cả, và 13 là hình vuông sắp thứ tự. Bảng của cuốn Handbook không có số 3 mà có không gian cùng kiểu trên $\mathbb R$, và đó là một tấm thẻ khác.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phản ví dụ | Một thành phố, một khẳng định đổ | Biết ngay là không thể có chứng minh |
| Định lý | Cái bệ mãi mãi trống | Thôi không đi tìm ví dụ nữa |
| Nhiều ví dụ | Mười hai thành phố gật đầu | Có một phỏng đoán, và chỉ là phỏng đoán |
| Tấm thẻ của một không gian | Bậc cao nhất và năm câu trả lời | Tìm một không gian có đúng những tính chất mình cần |
| Hai tấm thẻ giống nhau | Xóm Ẩn Sĩ và hàng người vô tận | Nhớ rằng một câu hỏi mới có thể tách chúng ra |
| Hình vuông sắp thứ tự | Cuốn từ điển có một con phố cho mỗi số | Compact, điểm nào cũng có danh sách, mà không có cuốn chung |

## Thử nghĩ xem

1. Những nơi nào trong phòng thỏa tiên đề đếm được thứ nhất mà không thỏa tiên đề thứ hai? Trong số đó có nơi nào compact không?
2. Hãy dựng một vùng ngoại ô lớn hơn, mỗi số thực một ngôi nhà, và khu mở khác rỗng vẫn chỉ được bỏ ra ngoài hữu hạn nhà. So với số 3, câu trả lời nào thay đổi? Nó đứng ở ô nào trong ba vòng phấn?
3. Một lá thư viết: *Chúng tôi chính quy, và cả thành phố có chung một cuốn danh bạ.* Nơi ấy leo đến bậc nào?

::: {.answers}
**Lời giải.** 1. Các số 6, 7, 10, 11, và sau này thêm 13. Chỉ số 13 là compact, vì thế phải có một bưu kiện mới giành được lọ mứt. 2. Không nhà nào còn danh sách riêng nữa. Lấy một danh sách bất kỳ các khu mở quanh $x$. Mỗi khu bỏ ra ngoài hữu hạn nhà, nên tất cả gộp lại chỉ bỏ ra ngoài số nhà xếp vừa một danh sách, và có một nhà $y\neq x$ nằm trong mọi khu ấy. Khu "tất cả trừ $y$" khi đó không chứa trọn khu nào trong danh sách. Vậy "Thứ nhất" và "Thứ hai" thành "không". Khả ly thì vẫn có, vì một danh sách gồm vô hạn nhà bất kỳ có mặt trong mọi khu mở không rỗng. Lindelöf và compact cũng vẫn có. Đó là ô nằm trong vòng khả ly và vòng Lindelöf mà ở ngoài vòng đếm được thứ nhất. 3. Chuẩn tắc. Có cuốn danh bạ thì chỉ cần một danh sách đèn, tức là Lindelöf, mà chính quy và Lindelöf thì chuẩn tắc.
:::

## Ghi chú lịch sử

**143 tấm thẻ.** Lynn Steen và Arthur Seebach đã gom những thành phố kiểu này vào một cuốn sách, *Counterexamples in Topology*. Sách có bảng tính chất của 143 không gian, mỗi không gian kèm danh sách những gì nó có và những gì nó thiếu. Nhiều ví dụ trong chương này của cuốn Handbook lấy từ đó. Bảng của chính cuốn Handbook có mười lăm không gian và mười tính chất. Trước khi tô một ô nào, chương trình vẽ bảng đem từng hàng ra đối chiếu với các định lý, để không ai vô ý bị đặt lên một cái bệ trống. Mười hai tấm thẻ của ông Edmund cũng đã qua bài kiểm tra ấy.

*Nguồn: Math 3.0 Handbook, G1, mục 6.5 và ghi chú của chương 6.*

**Cái bệ chưa có biển.** Năm 1933, Burton Jones, tác giả của bổ đề mà bạn đã gặp ở hai chiếc đồng hồ, hỏi: có phải mọi không gian Moore chuẩn tắc đều metric hóa được không, tức là các khu mở của nó có thể do một cây thước tạo ra không? Không gian Moore là không gian chính quy có một danh sách cách mắc đèn thuộc loại đặc biệt, mang tên thầy của ông, Robert Lee Moore. Suốt một thời gian dài, không ai tìm được một thành phố nói không, cũng không ai tìm được chứng minh. Câu hỏi ấy dẫn đến hàng trăm bài báo, cả về tô pô lẫn lý thuyết tập hợp. Cuối cùng người ta thấy nó nằm ngoài tầm của các tiên đề thông thường của lý thuyết tập hợp. Vậy có những khẳng định mà ta đứng đợi ở cả hai cánh cửa của Hình 1, và với các tiên đề ấy, không cửa nào mở.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Floyd Burton Jones", MacTutor History of Mathematics; Math 3.0 Handbook, G1, ghi chú của chương 6.*

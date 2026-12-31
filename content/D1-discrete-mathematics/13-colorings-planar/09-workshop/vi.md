---
title: Vụ đánh cược trong nhà kho
form: 2
quote: "Ra vào xin khép cửa, khi nào nhà kho lại có cửa."
by: "Mẩu giấy trên nhà kho của bác thợ sơn"
---

Sáng thứ Hai, bạn đứng trước nhà kho, tay cầm cây chổi sạch. Cửa vẫn chưa có, vì nó đã thành cây cầu nhỏ, nên từ ngoài nhìn vào thấy hết. Bác thợ sơn đã bắc một tấm ván lên hai cái thùng rỗng. Trên ván có tấm bản đồ tám đảo, một cuộn giấy gói hàng và một bát đậu khô ngâm nước từ tối hôm trước.

"Đánh cược trước đã," bác nói. "Rồi đến giấy. Đậu để sau cùng, đợi cho mềm đã."

Alice và Oliver ngồi trên thùng tím và thùng xanh lá. Euclid ngồi cạnh bát đậu. Mọi việc họ làm hôm ấy đều ở trang này, và bạn cũng làm được, bàn nào cũng xong, không cần đến sơn.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: sơn sao cho thật dở

Bạn cần hai bản đồ ở Hình 1, chép lại trên một tờ giấy lớn, và năm loại đồ nhỏ thay cho sơn. Lấy hạt đậu làm màu đỏ, đồng xu làm màu trắng, cúc áo làm màu xanh, nút bần làm màu vàng, cái kẹp giấy làm màu hồng. Luật chơi là luật Oliver đã học ở 13.2. Bạn được chọn đảo, nhưng không được chọn thùng. Lúc nào cũng phải lấy thùng đầu tiên, theo thứ tự đỏ, trắng, xanh, vàng, hồng, mà chưa hàng xóm nào có.

Mỗi bản đồ chỉ cần hai thùng là đủ. Lần này bạn hãy tìm cách mở thật nhiều thùng.

1. Khởi động với vòng sáu đảo. Hãy đi các đảo theo một thứ tự khiến bạn phải mở thùng thứ ba.
2. Rồi đến bản đồ tám đảo. Bác thợ sơn cuộc rằng bạn mở được bốn thùng.

Oliver đi tám đảo theo bảng chữ cái: A, C, E, F, G, K, L, M. Đến M cậu phải mở thùng xanh, và chỉ đến thế, ba thùng. Ở 13.2 cậu chẳng muốn mà mở đến bốn. Bây giờ muốn thì lại không được.

Đây có phải chuyện may rủi không? Tám đảo có $40320$ cách xếp thứ tự, và một cái máy tính đã thử hết. Trước khi nhìn bảng, bạn hãy đoán xem bao nhiêu cách mở đến bốn thùng.

| Số thùng đã mở | Số thứ tự ở vòng sáu đảo | Số thứ tự ở bản đồ tám đảo |
|---:|---:|---:|
| 2 | 480 | 12810 |
| 3 | 240 | 26880 |
| 4 | 0 | 630 |

Vậy cứ $64$ thứ tự mới có một thứ tự thắng cược. Đi bừa thì phải kiên nhẫn lắm. Tốt hơn là bắt đầu từ cuối, bằng một câu hỏi. Phải có một hòn đảo buộc ta mở thùng thứ tư. Lúc ấy quanh đảo phải có những màu gì? Và trước đó nữa, các hàng xóm của nó đã phải thấy những gì?

::: {.play #first-bucket}
![Hình 1. Hai bản đồ của bác thợ sơn. Đảo nào cũng chưa sơn.](figs/01-vi.svg)

Trên giấy: vòng sáu đảo có các cầu A-C, C-E, E-F, F-G, G-K và K-A. Bản đồ tám đảo có bảy cầu A-G, G-M, M-C, G-E, E-L, E-K và K-F. Vừa chơi vừa ghi thứ tự bên cạnh bản đồ, để còn lùi lại được một bước. Cuối trang này có một thứ tự cho mỗi bản đồ.
:::

### Thí nghiệm thứ hai: đường vẽ biết về nhà

Bạn cần bút chì và giấy gói hàng. Đặt bút xuống, vẽ một đường ngoằn ngoèo tùy thích rồi trở về đúng chỗ xuất phát mà không nhấc bút. Đường ấy được tự cắt mình bao nhiêu lần cũng được. Nhưng nó không được chạy trùng lên đoạn đã vẽ, và không được đi qua một chỗ cắt đến lần thứ ba. Thế là tờ giấy bị chia thành nhiều mảnh, và phần giấy ở ngoài cùng cũng là một mảnh.

![Hình 2. Đường vẽ của Oliver. Nó tự cắt mình tám lần.](figs/02-vi.svg)

Bây giờ hãy tô các mảnh. Hai mảnh có chung một đoạn đường thì phải khác màu. Nếu chỉ chạm nhau ở một chỗ cắt thì được giống nhau. Trước khi làm, bạn hãy đoán hai điều. Hình của bạn cần mấy thùng? Và nếu chỉ đếm các chỗ cắt, có biết được số mảnh không?

| Đường vẽ | Số chỗ cắt | Số mảnh | Số thùng |
|---|---:|---:|---:|
| Một vòng trơn | 0 | 2 | 2 |
| Hình số 8 | 1 | 3 | 2 |
| Cỏ ba lá có một mảnh ở giữa | 3 | 5 | 2 |
| Đường của Oliver | 8 | 10 | 2 |

"Số mảnh lúc nào cũng hơn số chỗ cắt là hai," Oliver nói, "và hai thùng thì lúc nào cũng đủ." Cậu vẽ thêm sáu đường nữa, đường sau rối hơn đường trước, và lần nào cũng đúng. Alice thì muốn biết vì sao.

Với số mảnh, quy tắc ở 13.5 là đủ. Coi các chỗ cắt là đảo và các đoạn đường nối chúng là cầu. Ở mỗi chỗ cắt có bốn đầu đoạn gặp nhau, mà mỗi đoạn có hai đầu. Vậy với $c$ chỗ cắt thì có $2c$ đoạn. Cứ đi theo đường vẽ là tới được mọi nơi, nên bản đồ không có phần nào rời ra, và với $f$ mảnh ta có

$$c-2c+f=2,\qquad\text{nên}\qquad f=c+2$$

(Vòng trơn không có chỗ cắt nên không có đảo nào. Ở đó cứ đếm thôi, được hai.)

Với số thùng, cô dùng phép đổi màu ở 13.7. Hãy lần ngón tay theo đường vẽ. Ngay khi ngón tay đến một điểm mà nó đã đi qua, nó vừa khép được một vòng không tự cắt mình. Bỏ vòng ấy ra. Phần còn lại vẫn là một đường biết về nhà, nên lại làm y như thế, cho đến khi hết đường. Bây giờ đường vẽ đã được tách thành các vòng, và mỗi đoạn thuộc về đúng một vòng.

![Hình 3. Đường của Oliver được tách ra. Ngón tay khép được vòng thứ nhất, rồi vòng thứ hai, và phần còn lại là vòng thứ ba.](figs/03-vi.svg)

Bắt đầu với tờ giấy mà mảnh nào cũng trắng. Rồi lấy từng vòng một, và với mỗi vòng thì đổi đỏ thành trắng, trắng thành đỏ ở tất cả những gì nằm trong vòng.

![Hình 4. Đường có một chỗ cắt gồm hai vòng. Đổi màu xong cho cả hai vòng thì tô đúng.](figs/04-vi.svg)

Hãy nhìn một đoạn bất kỳ và hai mảnh ở hai bên nó. Khi đến lượt cái vòng chứa đoạn ấy, một mảnh nằm trong, mảnh kia nằm ngoài, nên chỉ một mảnh đổi màu. Ở mọi lượt khác, hoặc cả hai cùng đổi, hoặc chẳng mảnh nào đổi. Lúc đầu chúng giống nhau, vậy cuối cùng chúng khác nhau. Đoạn nào cũng thế, nên hai thùng là đủ cho mọi đường biết về nhà, dù rối đến đâu.

![Hình 5. Đường của Oliver với hai màu. Ở hai bên mỗi đoạn, hai chữ luôn khác nhau.](figs/05-vi.svg)

Bây giờ hãy phá nó đi. Nhấc bút khi chưa về đến nhà, để một đầu đường treo lơ lửng giữa một mảnh. Khi ấy hai bên đoạn cuối cùng là cùng một mảnh, nên hai bên không thể có hai màu. Hoặc hãy vẽ một điểm có ba đường gặp nhau, như chỗ ba nước giáp nhau trong tập bản đồ. Ba mảnh quanh điểm ấy đôi một giáp nhau nên cần ba thùng. Đường biết về nhà không có điểm nào như vậy, vì đã đi vào thì nó lại đi ra.

### Thí nghiệm thứ ba: hạt đậu và tăm

Bạn cần một bát đậu khô đã ngâm nước một đêm và một hộp tăm. (Kẹo dẻo cũng tốt, nếu không có Oliver ở đó.) Cắm hạt đậu vào hai đầu tăm và dựng một khối kín mọi phía, không có chỗ lõm. Có hai luật. Quanh mặt nào cũng có số que tăm như nhau, và ở hạt đậu nào cũng có số que như nhau.

Có mấy loại khối như thế? Bác thợ sơn biết một, hình lập phương. Oliver nghĩ phải có đến hàng trăm. Bạn hãy tự đoán, rồi bắt đầu với các tam giác.

Nếu mỗi hạt có ba que thì bốn hạt là xong. Nếu mỗi hạt có bốn que thì cần sáu hạt, còn năm que thì cần mười hai hạt và nửa tiếng đồng hồ. Đến sáu que thì có chuyện lạ. Các tam giác nằm bẹp xuống bàn, và cứ làm mãi đến mép bàn cũng chẳng khép lại được gì. Với hình vuông cũng vậy. Ba hình ở mỗi hạt thì thành hình lập phương, bốn hình thì nằm bẹp. Với hình năm cạnh, ba hình ở mỗi hạt vẫn được, nhưng khối ấy có hai mươi hạt và xẹp xuống như cái lều cũ. Hình sáu cạnh thì nằm bẹp ngay, như tổ ong.

![Hình 6. Những thứ đứng trên tấm ván lúc giữa trưa. Các que nhạt màu là ở phía sau.](figs/06-vi.svg)

| Số que quanh một mặt | Số que ở một hạt | Số hạt | Số que | Số mặt |
|---:|---:|---:|---:|---:|
| 3 | 3 | 4 | 6 | 4 |
| 3 | 4 | 6 | 12 | 8 |
| 3 | 5 | 12 | 30 | 20 |
| 4 | 3 | 8 | 12 | 6 |
| 5 | 3 | 20 | 30 | 12 |

Ở dòng nào cũng vậy, lấy số hạt trừ số que rồi cộng số mặt thì được $2$. Phải thế thôi. Hãy kéo một mặt mở thật rộng, như cái lỗ trên quả bóng ở 13.5, rồi trải phẳng khối ấy lên bàn. Khi đó nó là một bản đồ không có cầu cắt nhau, và mặt vừa kéo mở chính là biển.

Vậy sao không có dòng thứ sáu? Hãy lấy hình lập phương trước. Nó có $12$ que, tức là $24$ đầu que. Ở mỗi hạt có ba đầu que gặp nhau, nên có $24:3=8$ hạt. Que nào cũng nằm ở mép của hai mặt, nên đếm quanh tất cả các mặt cũng được $24$ que. Mỗi mặt có bốn que, nên có $24:4=6$ mặt. Và $8-12+6=2$.

Bây giờ làm lại bằng chữ. Quanh mỗi mặt có $p$ que, ở mỗi hạt có $q$ que gặp nhau, và tất cả có $e$ que. Khi ấy có $\frac{2e}q$ hạt và $\frac{2e}p$ mặt. Quy tắc cho ta

$$\frac{2e}q-e+\frac{2e}p=2$$

Chia từng phần cho $2e$:

$$\frac1q-\frac12+\frac1p=\frac1e$$

Rồi cộng một nửa vào hai vế:

$$\frac1p+\frac1q=\frac12+\frac1e$$

Với hình lập phương thì đó là $\frac14+\frac13=\frac12+\frac1{12}$, và đúng như thế. Vế phải lúc nào cũng lớn hơn một nửa, nên hai phân số cộng lại cũng phải lớn hơn một nửa.

Cả hai số đều ít nhất là $3$. Mặt chỉ có hai que thì bên trong không còn chỗ nào, còn hạt chỉ có hai que gặp nhau thì ở đó không thành góc của một khối. Nếu cả hai đều từ $4$ trở lên thì tổng nhiều nhất là một nửa. Vậy một trong hai số là $3$, và khi đó số kia nhỏ hơn $6$, vì $\frac13+\frac16$ đúng bằng một nửa. Chỉ còn lại năm dòng của bảng. Sáu tam giác ở một hạt cho tổng đúng bằng một nửa, nên không thể làm thành khối kín nào. Bốn hình vuông hay ba hình sáu cạnh cũng vậy. (Còn chúng nằm bẹp là do các góc: sáu góc của những tam giác ấy ghép lại vừa đúng một vòng tròn.)

### Sơn đậu

Cuối cùng các hạt đậu được tô màu. Nhúng chúng vào nước củ dền, vào mực xanh, vào nghệ để có màu vàng, và để một số hạt trắng nguyên, nhưng xong rồi thì đừng ăn. Hai hạt ở hai đầu một que phải khác màu. Khối nào cũng trải phẳng được, nên theo 13.7 thì năm màu là đủ cho từng khối. Khối nào cần nhiều nhất? Alice nhìn khối mười hai hạt. Mỗi hạt ở đó có năm hàng xóm, và năm hạt ấy đứng thành một vòng. Vòng lẻ cần ba màu, còn hạt ở giữa cần màu thứ tư.

![Hình 7. Hai khối đã trải phẳng và tô màu, một khối sáu hạt và một khối mười hai hạt. Chữ cái là tên màu.](figs/07-vi.svg)

Khối mười hai hạt cần bốn màu, và bốn màu thì làm được. Với ba màu có thể tô khối sáu hạt, và cả khối lớn hai mươi hạt. Khối này trải phẳng ra chính là bản đồ thị trấn ở 13.5, và Hình 8 cho thấy nó với ba màu. Hai màu thì không đủ, vì năm hạt quanh một mặt làm thành một vòng lẻ. Ở hình lập phương ta đi từ hạt này sang hạt kia quanh các hình vuông, vòng nào cũng chẵn, nên hai màu là đủ. Khối nhỏ nhất cần bốn màu, vì bốn hạt của nó đôi một nối với nhau.

![Hình 8. Khối hai mươi hạt đã trải phẳng. Ba màu là đủ.](figs/08-vi.svg)

Đến chiều, khối hai mươi hạt thiếu mất một hạt. Euclid đang ngồi liếm chân.

## Câu đố

1. Bảy câu lạc bộ muốn họp ở phòng trong của quán cà phê. Chúng đứng thành một vòng, và mỗi câu lạc bộ có chung một thành viên với câu lạc bộ đứng trước và một thành viên với câu lạc bộ đứng sau. Không ai kịp dự hai cuộc họp trong một buổi tối. Cần mấy buổi tối, nếu phòng đủ rộng cho ba câu lạc bộ họp cùng lúc?
2. Một đảo có chín cây cầu, dẫn sang chín đảo nhỏ không có cầu nào khác. Chặn trên $\Delta+1$ nói gì? Theo luật lấy thùng đầu tiên còn dùng được, thứ tự tệ nhất mở mấy thùng?
3. Một khu vườn lát $5$ hàng, mỗi hàng $5$ viên gạch vuông. Con ốc sên muốn đi qua mỗi viên đúng một lần, lần nào cũng bò qua một cạnh sang viên kế bên, và dừng ở viên nằm cạnh viên xuất phát để còn bò về nhà. Nó làm được không? Còn trong khu vườn $4$ hàng, mỗi hàng $5$ viên?
4. Một bản đồ liền một mảnh có mười hai đảo, đảo nào cũng có đúng bốn cầu. Bác thợ sơn đã mua năm thùng để phòng xa. Bác có thể đem trả thùng nào trước khi bắt đầu?
5. Một bản đồ liền một mảnh, không có cầu cắt nhau, đảo nào cũng có ba cầu. Mỗi vùng nước, kể cả biển, có bốn hoặc sáu cầu bao quanh. Có bao nhiêu vùng nước có bốn cầu? (Không ai cho bạn biết có mấy đảo.)
6. Có tám đảo, mỗi đảo có cầu sang sáu đảo khác. Có vẽ được bản đồ này mà không có cầu nào cắt nhau không?
7. Oliver vẽ năm đường thẳng chạy suốt tờ giấy, từ mép này sang mép kia, tùy ý. Các mảnh cần mấy màu, nếu hai mảnh có chung một đoạn đường phải khác màu?
8. Mười đội chèo thuyền, đội nào cũng gặp mọi đội khác một lần, mỗi đội mỗi ngày nhiều nhất một cuộc. Cần mấy ngày? Hãy đặt chín cái chén lên đĩa, ấm trà là đội $10$ ở giữa, chén $1$ ở trên cùng. Ngày thứ nhất ai đua với đội $4$?
9. "Có bảy đảo thì bác chẳng dám cuộc như thế," bác thợ sơn nói. "Với bản đồ không có vòng thì không." Bác nói có đúng không?

::: {.answers}
**Lời giải.**

1. Ba. Vòng này lẻ nên hai buổi tối không đủ. Ba buổi thì được: đỏ, trắng, đỏ, trắng, đỏ, trắng, xanh. Không buổi nào có quá ba câu lạc bộ.
2. Chặn trên nói là mười. Luật ấy không bao giờ mở quá hai thùng. Đảo nhỏ chỉ có một hàng xóm, nên nhiều nhất một thùng bị chặn, và nó thành đỏ hoặc trắng. Đảo lớn thành đỏ nếu đi trước tiên. Nếu không, các đảo nhỏ đi trước nó đều chưa có hàng xóm nào được sơn nên đều đỏ, và nó thành trắng.
3. Tô các viên gạch đỏ trắng xen kẽ như bàn cờ. Bước nào cũng đổi màu. Một chuyến đi vòng qua $25$ viên sẽ là một vòng lẻ, mà bản đồ tô được hai màu thì không có vòng lẻ. Vậy không làm được. Với $4\cdot5=20$ viên thì được. Ốc sên bò hết cột đầu tiên, qua bốn viên. Rồi nó uốn khúc qua phần còn lại của bốn hàng mà về: theo hàng trên cùng đến cuối, theo hàng kế tiếp quay lại cột thứ hai, cứ thế tiếp tục. Hết bốn hàng thì nó đứng ngay cạnh viên đầu tiên.
4. Thùng hồng. Bản đồ không phải vòng lẻ, vì đảo nào cũng có bốn cầu. Các đảo cũng không phải đôi một nối với nhau, vì nếu thế thì mỗi đảo trong mười hai đảo có mười một cầu. Vậy theo định lý Brooks, bốn thùng là đủ.
5. Sáu, lúc nào cũng thế. Gọi số đảo là $v$. Đảo nào cũng có ba đầu cầu, mà mỗi cầu có hai đầu, nên có $\frac{3v}2$ cầu. Theo 13.5 thì có $2-v+\frac{3v}2=2+\frac v2$ vùng nước. Bây giờ gọi $a$ là số vùng nước bốn cầu và $b$ là số vùng nước sáu cầu. Tất cả là $a+b=2+\frac v2$ vùng nước. Đếm cầu quanh các vùng thì cầu nào cũng được đếm hai lần, nên $4a+6b=3v$. Sáu lần đẳng thức thứ nhất trong hai đẳng thức này là $6a+6b=12+3v$. Trong đó ta viết $4a+6b$ thay cho $3v$, được $6a+6b=12+4a+6b$. Vậy $2a=12$ và $a=6$. Các đỉnh và các cạnh của hình lập phương là một bản đồ như thế, với $b=0$.
6. Không. Có $8\cdot6:2=24$ cầu, mà không cắt nhau thì nhiều nhất chỉ được $3\cdot8-6=18$.
7. Hai. Vẽ từng đường một, và với mỗi đường mới, đổi hai màu cho nhau ở một phía của nó. Lý do giống hệt như với đường vẽ biết về nhà.
8. Chín ngày, cho $45$ cuộc đua, mỗi ngày năm cuộc. Các chén chèo ngang qua đĩa là 2-9, 3-8, 4-7 và 5-6. Vậy đội $4$ đua với đội $7$, còn ấm trà đua với đội $1$.
9. Đúng. Hãy lần ngược từ hòn đảo mở thùng vàng. Nó có một hàng xóm đỏ, một hàng xóm trắng, một hàng xóm xanh. Đảo trắng trước đó đã có một hàng xóm đỏ. Đảo xanh đã có một hàng xóm đỏ và một hàng xóm trắng, mà đảo trắng này lại có một hàng xóm đỏ. Nếu hai trong số các đảo ấy là một thì bản đồ có vòng. Vậy đó là $1+1+2+4=8$ đảo khác nhau.

*Vụ cược của bác thợ sơn.* Với vòng sáu đảo, chẳng hạn hãy đi theo thứ tự A, F, G, C, E, K. A và F thành đỏ, G và C thành trắng, còn E đứng giữa một đảo trắng và một đảo đỏ nên phải mở thùng xanh. Với tám đảo, hãy đi A, C, F, L, M, K, E, G. Bốn đảo đầu là các đảo cuối đường và đều thành đỏ. M và K mỗi đảo có một hàng xóm đỏ nên thành trắng. E có một hàng xóm đỏ và một hàng xóm trắng nên thành xanh. Còn G thấy đỏ ở A, trắng ở M và xanh ở E. Thế là nó mở thùng vàng, và bác thợ sơn thắng cược.
:::

## Sổ tay của cả chương

Khi trời tối, không còn nhìn rõ hạt đậu nữa, Alice chép cả chương lên mặt sau tờ giấy gói hàng.

| Truyện | Câu hỏi | Điều gì quyết định | Coi chừng |
|---|---|---|---|
| Sáu môn thi, ít buổi sáng | Ít nhất mấy buổi sáng? | Một lịch thi, và lý do vì sao ít hơn thì hỏng | Có lịch thi mới xong một nửa |
| Thùng sơn đầu tiên còn dùng được | Có khi nào bị kẹt không? | $\chi\le\Delta+1$, với mọi thứ tự | Thứ tự quyết định hóa đơn |
| Đỏ trắng, hay là chịu | Hai màu có đủ không? | Đủ, nếu không có vòng lẻ | Không có tam giác thì vẫn chưa chắc |
| Bớt được một màu | Có để thùng cuối lại cửa hàng được không? | Sơn từ xa về gần, $\chi\le\Delta$ | Vòng lẻ, và khi các đảo đôi một nối với nhau |
| Đảo trừ cầu cộng vùng nước | Có mấy vùng nước? | $v-e+f=2$ | Đếm cả biển, và chỉ khi liền một mảnh |
| Ba ngôi nhà, ba cái giếng | Có đủ chỗ cho chín lối đi không? | Cần $20$ bên, chỉ có $18$ | Chặn trên chỉ cấm chứ không hứa |
| Năm thùng sơn cho mọi bản đồ | Năm thùng có đủ cho mọi bản đồ không? | Hòn đảo trong túi, và cái hàng rào | Bốn màu cũng đủ, điều ấy ta tạm tin |
| Sơn những cây cầu | Các cuộc đua cần mấy ngày? | $\Delta$ hoặc $\Delta+1$, và cái đĩa bánh | Số đội lẻ thì cần thêm một ngày |

Cô kẻ một đường ở dưới rồi viết ra điều chung của các truyện. *Một cách sơn cho thấy một số là đủ. Muốn biết số nhỏ hơn là thiếu thì cần một lý do đúng cho mọi cách sơn cùng một lúc.*

::: {.verse}
**Bác thợ sơn hỏi**

| Bác sơn dạy hỏi một câu:
| Mấy thùng ít nhất mà đâu cũng vừa?
| Bốn thùng xong cả rồi chưa?
| Ba thùng không đủ, phải thưa rõ lời.
|
| Vòng kia mà lẻ thì thôi,
| Hai thùng chẳng đủ, phải mời thùng ba.
| Đếm từng bên cỏ cũng ra,
| Thùng nào bớt được thì ta cất đi.
:::

## Cánh cửa tiếp theo

Buổi tối, chuyến thuyền sữa chở về sáu người khách bị sương mù giữ lại ở những đảo ngoài khơi, và giáo sư Abel mời tất cả ở lại ăn tối. Trong số họ có người đã từng gặp nhau, có người chưa. Trong lúc chờ xúp nóng, ông vẽ sáu chấm lên chỗ giấy gói hàng còn lại rồi hỏi mượn bác thợ sơn hai cây bút chì. Giữa hai người đã gặp nhau, ông vẽ một đường đỏ, còn giữa hai người chưa gặp nhau, ông vẽ một đường xanh đứt nét.

"Thế hai đường nào phải khác màu ạ?" Oliver hỏi.

"Chẳng đường nào cả," giáo sư nói. "Lần này không ai được chọn màu. Màu của đường chỉ cho biết hai người đã gặp nhau hay chưa."

Oliver tin chắc thế thì sẽ lộn xộn lắm. Giáo sư đặt hai cây bút chì xuống cạnh mấy cái thìa xúp. "Có đủ màu thì giữ được trật tự cho từng cặp một," ông nói. "Chỉ có hai màu thì trật tự có tự đến không?"

![Hình 9. Sáu chấm cho sáu người khách. Phần lớn các đường vẫn chưa vẽ.](figs/09-vi.svg)

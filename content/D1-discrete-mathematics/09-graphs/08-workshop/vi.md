---
title: Chiếc ghế dài dưới gầm cầu thang
form: 2
quote: "Ai lỡ ăn mất một góc nhà thì phải khai ra trước khi bắt đầu đo."
by: "Giấy dán phía trên bát nho"
---

Chiếc ghế dài trong căn buồng dưới gầm cầu thang rộng vừa cho một người rưỡi. Trên ghế có ba tấm gỗ cắm ghim, một bát nho, một hộp tăm và một lọ đồng xu. Bà giữ bản đồ đi vắng, còn con mèo đã được dặn là không nằm lên mấy tấm gỗ. Bản đồ ở đây vẫn như trong cả chương: những chấm, và các đường nối giữa chúng, còn chấm nằm ở đâu thì không quan trọng. Mời bạn ngồi xuống và xắn tay áo lên.

## Phòng thí nghiệm

### 1. Những chiếc ghim đổi chỗ

Trên mặt ghế có vẽ một hình mẫu: sáu chấm xếp thành vòng, thêm một đường từ chấm trên cùng xuống chấm dưới cùng. Mỗi tấm gỗ có sáu chiếc ghim và bảy sợi chỉ thun. Mỗi lần, hai chiếc ghim được đổi chỗ cho nhau, và chỉ đi theo ghim. Tấm gỗ được coi là xong khi cả bảy sợi nằm trên bảy đường của hình mẫu.

::: {.play #moving-pins}
![Hình 1. Hình mẫu, và ba tấm gỗ lúc bắt đầu.](figs/01-vi.svg)

**Tấm nào trong ba tấm gỗ không bao giờ làm xong được?** Bạn đoán trước đi, chỉ nhìn các tấm gỗ lúc bắt đầu.

Trên giấy thì làm như sau. Vẽ hình mẫu to bằng cái đĩa ăn cơm. Viết các số từ $1$ đến $6$ lên sáu đồng xu rồi đặt lên các chấm, $1$ ở trên cùng, các số sau đi theo chiều kim đồng hồ. Sau đó chọn một danh sách. Sợi $13$ là sợi khớp nếu hai đồng xu $1$ và $3$ nằm ở hai đầu một đường của hình mẫu. Đếm số sợi khớp, đổi chỗ hai đồng xu, rồi đếm lại.

| Tấm gỗ | Bảy sợi chỉ |
|---|---|
| I | $13,15,25,26,34,45,46$ |
| II | $12,14,16,23,24,35,56$ |
| III | $13,14,23,24,26,35,56$ |

Trên màn hình thì chọn một tấm, rồi bấm hai chiếc ghim muốn đổi chỗ. Máy đếm số sợi khớp giúp bạn.
:::

Đây là kết quả. Đoán xong hãy đọc.

| Tấm gỗ | Số sợi khớp lúc đầu | Số sợi khớp nhiều nhất | Cần mấy lần đổi |
|---|---:|---:|---:|
| I | 2 | 7 | 3 |
| II | 5 | **6** | 2 |
| III | 3 | 7 | 3 |

Tấm khởi đầu tốt nhất lại chính là tấm không bao giờ xong. Nếu đặt ghim của tấm I theo chiều kim đồng hồ, kể từ trên cùng, là $4,3,1,5,2,6$, hoặc ghim của tấm III là $2,4,1,3,5,6$, thì cả bảy sợi đều khớp. Còn tấm II lúc nào cũng thừa ra một sợi. Máy tính đã thử đủ $720$ cách đặt ghim của tấm này, nhưng chỉ cần nhìn danh sách là thấy lý do. Ba sợi $12$, $14$ và $24$ làm thành một tam giác, và có dời ghim thế nào thì tam giác ấy cũng không mở ra được. Hình mẫu thì không có tam giác: đi dọc theo vòng và tô các chấm lần lượt đỏ, trắng, đỏ, trắng, ta thấy mỗi đường trong bảy đường có một đầu đỏ và một đầu trắng. Ba chấm đôi một nối với nhau thì phải cần đến ba màu.

Cả ba tấm đều có sáu chấm, bảy đường và các bậc $3,3,2,2,2,2$. Những con số ấy không nói được gì ở đây, nên phải tìm một thứ khác, chẳng hạn tam giác.

### 2. Ngôi nhà bằng nho

Bạn cần một bát nho và một hộp tăm. Mỗi quả nho là một chấm, mỗi que tăm là một đường nối. Bạn dựng một thứ gì đó mà **quả nho nào cũng cắm đúng ba que tăm**, và không que nào có đầu bỏ trống. Với bao nhiêu quả nho thì làm được? Bạn thử $4,5,6,7$ và $8$ quả xem, và nhớ đoán trước khi dựng.

![Hình 2. Một góc của ngôi nhà. Mỗi quả nho phải giữ ba que tăm.](figs/02-vi.svg)

Đoán xong hãy đọc tiếp. Mỗi que tăm có hai đầu, đầu nào cũng cắm vào một quả nho. Nếu có $n$ quả nho thì có $3n$ đầu tăm, và số que bằng một nửa số ấy.

| Số quả nho | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|
| Số đầu tăm | 12 | 15 | 18 | 21 | 24 |
| Số que tăm | 6 | không được | 9 | không được | 12 |

Với năm hay bảy quả nho, lúc nào cũng thừa một đầu tăm, đúng như bổ đề bắt tay ở truyện 9.3 đã nói. Bốn quả làm thành hình chóp, sáu quả thành cái lều ba mặt, tám quả thành khối lập phương. Những số chẵn lớn hơn cũng làm được cả: đặt hai vòng bằng nhau chồng lên nhau, rồi nối chúng bằng những que tăm dựng đứng.

Bây giờ lại lấy sáu quả nho, ba quả xanh và ba quả đen. Nối mỗi quả xanh với mỗi quả đen. Đó là bản đồ $K_{3,3}$ ở truyện 9.4, và mỗi quả nho giữ ba que tăm. Bạn dựng thử xem.

Không dựng được, và lần này lý do không nằm ở một con số. Ta giữ yên ba quả đen. Quả xanh phải cách đều cả ba, mỗi khoảng cách bằng đúng một que tăm. Nếu ba quả đen không thẳng hàng thì trong mặt phẳng của chúng có một điểm cách đều cả ba. Dựng một đường thẳng đứng qua điểm ấy. Mọi chỗ cách đều ba quả nho đều nằm trên đường này. Càng lên cao thì khoảng cách càng dài, càng xuống thấp cũng thế. Cho nên một que tăm chỉ vừa ở nhiều nhất hai chỗ, một ở trên và một ở dưới. (Nếu ba quả đen thẳng hàng thì không có chỗ nào.) Quả xanh thứ ba không còn chỗ đứng. Dùng những sợi chỉ dài ngắn khác nhau thì làm được ngay.

![Hình 3. Ba quả nho đen và hai chỗ dành cho quả xanh. Đường nét đứt gồm mọi điểm cách đều ba quả đen.](figs/03-vi.svg)

Thế là đôi tay quả có tìm ra một điều không cái bảng nào nói. Cái bảng biết ai nối với ai, còn dài ngắn thì không biết. Mà que tăm nào cũng dài như nhau, và chuyện ấy đã ra khỏi phạm vi của đồ thị rồi.

### 3. Những chồng xu

Bạn xếp vài chồng xu lên bàn. Mỗi chồng là một hòn đảo, chiều cao của chồng cho biết đảo ấy có mấy cây cầu. Có bản đồ nào với những con số như thế, mà giữa hai đảo có nhiều nhất một cây cầu không? Ở truyện 9.3, ta trả lời câu này bằng các tấm thẻ. Đây là trò chơi ấy với những đồng xu, và chơi xong thì cũng dựng được luôn tấm bản đồ.

Cất chồng cao nhất đi. Nếu chồng ấy có $k$ đồng thì lấy một đồng ở mỗi chồng trong $k$ chồng khác, và ghi lại một cây cầu đến từng chồng đó. Rồi lại bắt đầu với những gì còn lại. Hết sạch xu là bạn thắng. Nếu số chồng khác còn xu ít hơn $k$ thì bạn bị tắc.

Nên lấy xu ở $k$ chồng nào, những chồng cao nhất hay những chồng thấp nhất? Dọn các chồng nhỏ trước thì có vẻ tử tế hơn. Bạn thử cả hai cách với các chồng $2,2,1,1$ xem.

Chơi xong hãy đọc tiếp. Nếu lấy ở những chồng thấp nhất thì hai chồng nhỏ biến mất, và một chồng hai đồng đứng trơ trọi. Nếu lấy ở những chồng cao nhất thì mọi thứ trôi chảy, và các cây cầu làm thành một đường đi qua bốn đảo. Vậy là cách tử tế bị tắc, dù bản đồ thật ra có tồn tại. Lấy ở những chồng cao nhất thì trò chơi không bao giờ đánh lừa bạn, và đó là điều truyện 9.3 đã chỉ ra.

![Hình 4. Cùng bốn chồng xu, chơi hai lần. Bên trên lấy ở các chồng cao nhất, bên dưới lấy ở các chồng thấp nhất. Con số trên mũi tên cho biết bước ấy vẽ thêm mấy cây cầu.](figs/04-vi.svg)

Thử thêm mấy bộ này nữa:

| Các chồng xu | Kết cục | Điều đó có nghĩa là |
|---|---|---|
| $4,3,3,3,3$ | hết sạch xu | có bản đồ như thế |
| $5,5,3,2,2,1$ | tắc ở $4,2,1,1,0$ | không có |
| $3,3,3,3,3$ | còn lại một đồng | không có, giống như năm quả nho |

Hàng thứ hai thì không cần chơi cũng thấy. Trong sáu hòn đảo, đảo có năm cây cầu được nối với tất cả các đảo khác. Có hai đảo như thế, nên mỗi đảo trong bốn đảo còn lại có ít nhất hai cây cầu, không thể có đảo nào chỉ có một.

## Câu đố

Mấy câu đầu làm nhanh thôi. Đến câu cuối thì nên lấy một bàn cờ và bốn quân cờ.

1. Có các chữ in hoa E, F, H, T, X và Y. Đặt một chấm ở mỗi đầu nét và ở mỗi chỗ các nét gặp nhau hoặc gãy góc. Khi ấy mỗi chữ là một đồ thị. Hai chữ nào là cùng một đồ thị?
2. Chuột đã gặm mất một cái bảng gồm các số $0$ và số $1$. Bảng ấy thuộc về một đơn đồ thị có các chấm $a,b,c,d,e$. Chỉ còn lại tổng của các hàng: $4,2,2,1,1$. Bạn viết lại cái bảng được không?
3. Đường chéo chính của $A^2$ có tổng bằng $14$. Đồ thị có bao nhiêu đường nối? Với một đơn đồ thị khác, có người nói rằng đường chéo chính của $A^3$ có tổng bằng $10$. Bạn nghĩ sao?
4. Hai đầu của mỗi đường nối trong một đồ thị phải đội mũ khác màu, và chỉ có hai màu mũ. Đồ thị này là đơn đồ thị và có mười chấm. Đồ thị có nhiều nhất bao nhiêu đường nối?
5. Chiếc vòng năm chấm có cùng hình dạng với đồ thị bù của mình. Còn một loại đồ thị năm chấm nữa cũng làm được như vậy. Đó là loại nào? Gợi ý: bắt đầu từ một tam giác.
6. Cho bốn chấm, và phải vẽ ba đường nối. Có bao nhiêu loại đồ thị, nếu những đồ thị cùng hình dạng được tính là một loại? Mỗi loại có bao nhiêu đồ thị khi các chấm có tên?
7. Sáu người đến ăn tối, đi thành ba cặp, và một trong ba cặp là Alice với Oliver. Một số người bắt tay nhau, nhưng không ai bắt tay người đi cùng mình, và không hai người nào bắt tay nhau hai lần. Rồi Oliver hỏi năm người còn lại xem mỗi người đã bắt tay mấy người. Cậu nghe được năm con số khác nhau. Alice đã bắt tay mấy người?
8. Trên bàn cờ ba hàng, mỗi hàng ba ô, có hai quân mã trắng ở trên, tại ô $1$ và ô $3$, và hai quân mã đen ở dưới, tại ô $7$ và ô $9$. Quân mã đi thẳng hai ô rồi sang ngang một ô, và phải đến một ô trống. Trắng và đen có đổi chỗ cho nhau được không? Cần bao nhiêu nước đi? Và hai quân trắng có thể đến ô $1$ và ô $9$ trong khi hai quân đen đứng ở ô $3$ và ô $7$ không?

![Hình 5. Bàn cờ của câu 8, và hai nước nhảy từ ô 1.](figs/05-vi.svg)

::: {.answers}
**Lời giải.**

1. T và Y. Cả hai đều có một chấm ở giữa nối với ba đầu nét. Các chữ khác có bậc là $3,2,2,1,1,1$ với E, $3,2,1,1,1$ với F, $3,3,1,1,1,1$ với H và $4,1,1,1,1$ với X. Bốn chữ này đôi một khác nhau, và cũng khác T và Y, vốn có bậc $3,1,1,1$.
2. Chấm $a$ có bậc $4$ nên được nối với tất cả các chấm khác. Như thế $d$ và $e$ đã đủ, còn $b$ và $c$ mỗi chấm thiếu một đường. Đường ấy chỉ có thể là $bc$. Các hàng là $01111$, $10100$, $11000$, $10000$, $10000$.
3. Đường chéo chính của $A^2$ chứa các bậc, và tổng các bậc bằng hai lần số đường nối. Vậy có $7$ đường. Tổng đường chéo chính của $A^3$ bằng sáu lần số tam giác. Số $10$ không chia hết cho $6$, nên người ấy đã tính nhầm.
4. Nhiều nhất $25$. Đường nào cũng đi từ một mũ đỏ đến một mũ trắng. Với $5$ mũ đỏ và $5$ mũ trắng, có nhiều nhất $5\cdot5=25$ đường, với $4$ và $6$ thì nhiều nhất $4\cdot6=24$, rồi $3\cdot7=21$, $2\cdot8=16$, $1\cdot9=9$ và $0\cdot10=0$. Đồ thị $K_{5,5}$ có đủ $25$ đường.
5. Một tam giác $1,2,3$, thêm một chấm nối vào $1$ và một chấm nối vào $2$, tức là $12,13,23,14,25$. Các đường còn thiếu là $15,24,34,35,45$. Chúng làm thành tam giác $3,4,5$, với $2$ nối vào $4$ và $1$ nối vào $5$.
6. Ba loại. Tam giác với một chấm đứng riêng: $4$ đồ thị, mỗi chấm đứng riêng cho một. Ngôi sao: $4$ đồ thị, mỗi chấm ở giữa cho một. Đường đi: $12$ đồ thị, vì bốn cái tên có $24$ thứ tự, và mỗi đường đi đọc được từ hai đầu. Cộng lại là $20$, đúng bằng số cách chọn ba trong sáu cặp.
7. Hai. Không ai bắt tay được quá bốn người, nên năm con số là $0,1,2,3,4$. Người có số $4$ đã bắt tay mọi người trừ người đi cùng mình. Vì thế ai được bắt tay cũng có ít nhất $1$, và người có số $0$ chính là người đi cùng. Cho hai người này về, mỗi người còn lại bớt đi một cái bắt tay. Bây giờ nếu Oliver hỏi lại, ba người kia sẽ đáp $0,1,2$. Cũng theo lẽ ấy, người có $2$ và người có $0$ là một cặp, và họ cũng về. Còn lại Alice, lúc này có $0$, lúc đầu có $2$.
8. Ta vẽ đồ thị của các nước nhảy, như trong Hình 6. Đó là một chiếc vòng, $1,6,7,2,9,4,3,8$ rồi trở lại $1$, còn ô giữa $5$ đứng một mình. Trên vòng không ai vượt được ai, nên thứ tự quanh vòng vẫn là trắng, đen, đen, trắng. Như thế chỉ có một cách đổi chỗ: mỗi quân đến ô đối diện với ô của mình trên vòng, và đi chiều nào cũng cách bốn nước. Vậy cần ít nhất $16$ nước. Với $16$ nước thì làm được, nếu cả bốn quân đi cùng một chiều và thay phiên nhau. Câu hỏi cuối cùng có câu trả lời là không. Khi ấy các ô $1,7,9,3$ trên vòng sẽ có trắng, đen, trắng, đen. Hai quân trắng không còn đứng cạnh nhau, mà thứ tự ấy thì không bao giờ xuất hiện.

![Hình 6. Vòng các nước nhảy với những quân mã trên đó: lúc đầu, sau 16 nước, và thứ tự không bao giờ xuất hiện. Ô trống có màu nhạt.](figs/06-vi.svg)
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải dè chừng |
|---|---|---|
| Trên bản đồ còn lại những gì? | Các chấm, và ai nối với ai | Độ dài, vị trí và tên phố đã mất |
| Có thể có bao nhiêu đường nối? | Trong đơn đồ thị, nhiều nhất $n(n-1)/2$ | Có hai cây cầu giữa cùng hai chấm thì không còn là đơn đồ thị |
| Các bậc cộng lại được bao nhiêu? | Hai lần số đường nối | Chỉ riêng tổng chẵn thì chưa chứng tỏ có bản đồ |
| Nên quen những đồ thị nào? | $K_n$, $K_{p,q}$, chiếc vòng, đường đi, ngôi sao, khối lập phương | Vòng cần ít nhất ba chấm |
| Đồ thị bù nói gì? | Đồ thị bù có đúng những đường còn thiếu | Các chấm vẫn giữ nguyên |
| Hai bản đồ có là một không? | Có, nếu một cách ghép đưa đường vào đường, chỗ trống vào chỗ trống | Các con số bằng nhau chưa chứng minh được, một con số khác nhau thì bác bỏ được |
| Cất một tấm bản đồ thế nào? | Bằng một cái bảng, hoặc bằng danh sách láng giềng | Nhiều chấm mà ít đường: dùng danh sách |

::: {.verse}
**Tấm bản đồ bỏ bớt**

| Bỏ đi hướng bắc, đường dài,
|     Chỉ ghi ai nối với ai trên đời.
| Đếm đầu mọi sợi chỉ rồi,
|     Được hai lần số đường thôi, chẳng lầm.
|
| Dời ghim, sợi chỉ chẳng cần
|     Tháo ra, hình đổi trăm lần chẳng sao.
| Hỏi hai bản giống thế nào,
|     Thì đem từng chấm ghép vào mới tin.
|
| Một con số lệch, khỏi nhìn:
|     Hai bên hai bản, khỏi tìm, khỏi so.
:::

## Cánh cửa tiếp theo

Buổi tối, bà giữ bản đồ trở về, đếm lại số nho và không nói gì. Bà đặt mấy tấm gỗ lên kệ rồi viết dòng cuối cùng vào quyển sổ cái. Vẽ một tấm bản đồ, đếm nó, so sánh nó và cất nó đi thế nào, căn buồng này đều đã ghi đủ.

Mèo Euclid thì ngủ đã chán. Mèo nhảy khỏi ghế, chui qua ô cửa nhỏ và đi mất. Alice lấy bản đồ thành phố, đặt ngón tay lên chấm của tòa thị chính và thử đoán đường đi của con mèo. Từ đó có một đường dẫn sang chấm kế tiếp, rồi từ chấm ấy lại một đường nữa. Cô có thể đi thành vòng, có thể ghé cùng một chấm ba lần, và có thể lạc vào một góc mà chỉ còn lối quay lại.

Mấy quân mã trên bàn cờ nhỏ đã cho thấy trước điều ấy: tám ô thông với nhau, còn ô thứ chín thì không cách nào tới được. Với các hòn đảo, chuyện ấy có xảy ra không? Giả sử ngày mai người ta đóng một cây cầu. Từ mọi nơi có còn đường về nhà không? Tấm bản đồ đã xong. Trên đó, ta đi được đến đâu?

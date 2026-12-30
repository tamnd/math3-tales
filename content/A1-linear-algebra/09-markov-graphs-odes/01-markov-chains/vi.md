---
title: Người du hành chọn đường bằng đồng xu
form: 2
quote: "Cậu ấy bảo tôi còn nợ một lần sấp. Tôi chẳng nhớ đã vay ai bao giờ."
by: "Đồng xu của Oliver, sau bốn lần ngửa"
---

Thành phố có ba quảng trường, và quảng trường nào cũng tin mình mới là trung tâm. Quảng trường Đồng Hồ có ngọn tháp. Quảng trường Đài Phun Nước có đài phun bằng đá cẩm thạch. Quảng trường Sách có một dãy sạp sách cũ và lấy làm hãnh diện vì đã đọc hết mọi thứ. Thành phố này không bao giờ ngủ. Lúc nào cũng có người đi từ quảng trường này sang quảng trường kia, nên đèn đường thắp suốt đêm, phòng khi người ấy lạc lối.

Người ấy thường là ông Arthur. Ông lịch thiệp, mặc áo choàng dài, và đã thôi tự quyết định từ nhiều năm nay vì việc đó làm ông mệt. Một đồng xu bạc quyết định thay ông. Cứ mỗi lần tháp đổ chuông báo giờ, ông Arthur lại tung đồng xu. Ngửa thì ông ở lại thêm một giờ. Sấp thì ông đi sang quảng trường kế tiếp: từ Đồng Hồ sang Đài Phun Nước, từ Đài Phun Nước sang Sách, rồi từ Sách trở về Đồng Hồ.

Một buổi sáng, đúng tám giờ, ông Arthur uống xong tách trà trong quán ở quảng trường Đồng Hồ, tung đồng xu, và bỏ quên chiếc mũ. Oliver thấy mũ trên ghế liền chạy ra, nhưng ngoài phố chẳng còn ai.

"Trưa nay thì tìm ông ấy ở đâu ạ?" Oliver hỏi.

"Đến ông ấy còn chẳng biết," anh bồi bàn đáp. "Phải hỏi đồng xu đã."

Vậy là cả thành phố không ai chỉ được cho Oliver phải đem mũ đi đâu. Nhưng thế thì đành chịu hết hay sao?

## Cái cây mọc ra khỏi quán trà

Oliver quyết định ghi lại tất cả những gì có thể xảy ra. Tám giờ là một dấu chấm. Từ dấu chấm ấy cậu vẽ hai nhánh, một nhánh cho mặt ngửa, một nhánh cho mặt sấp. Đầu mỗi nhánh lại mọc ra hai nhánh nữa.

![Hình 1. Ba quảng trường. Cứ mỗi giờ, một nửa khả năng ở lại và một nửa đi tiếp.](figs/01-vi.svg)

Sau năm giờ, cái cây có $32$ đầu nhánh và kín cả mặt bàn. Sau mười giờ nó có $2^{10}=1024$ đầu nhánh, bò qua sàn nhà rồi chui dưới khe cửa ra phố. Sau hai mươi giờ nó sẽ có hơn một triệu, mà lúc này đã có một bà đi đường buộc nhờ con chó vào đó rồi.

![Hình 2. Cái cây của Oliver. Mỗi giờ, số đầu nhánh tăng gấp đôi. Màu cho biết đầu nhánh kết thúc ở quảng trường nào.](figs/02-vi.svg)

Cái cây không sai chỗ nào. Nó chỉ vô dụng, vì nó giữ lại những thứ không ai cần. Rất nhiều nhánh kết thúc ở cùng một quảng trường, mà người đang cầm chiếc mũ thì chỉ cần biết quảng trường nào, chứ không cần biết ông Arthur đã đi vòng vèo ra sao để tới đó.

## Ba mươi hai viên đường

Cô bé Alice đẩy cái cây sang một bên và kéo bát đường lại gần. Cô vẽ lên khăn trải bàn ba vòng tròn, mỗi vòng là một quảng trường, rồi bỏ $32$ viên đường vào vòng Đồng Hồ. Những viên đường ấy không phải là ông Arthur. Đó là khả năng ông có mặt ở đấy, chia làm $32$ phần bằng nhau. Lúc tám giờ, chắc chắn ông ở quảng trường Đồng Hồ, nên toàn bộ khả năng nằm ở đó.

Rồi cô cho một giờ trôi qua. Trong mỗi vòng, một nửa số đường ở lại, một nửa chuyển sang vòng kế tiếp. Cô làm năm lần như thế, lần nào cũng dời cả ba đống cùng một lúc.

| Số giờ kể từ tám giờ | Đồng Hồ | Đài Phun Nước | Sách |
|---|---:|---:|---:|
| 0 | 32 | 0 | 0 |
| 1 | 16 | 16 | 0 |
| 2 | 8 | 16 | 8 |
| 3 | 8 | 12 | 12 |
| 4 | 10 | 10 | 12 |
| 5 | 11 | 10 | 11 |

![Hình 3. Những viên đường sau 0, 1, 2 và 5 giờ. Đường chuyển chỗ, nhưng lúc nào cũng đủ 32 viên.](figs/03-vi.svg)

Đến đây Alice phải dừng, vì sang giờ thứ sáu thì phải lấy dao cắt đường. Nhưng câu hỏi của Oliver đã có lời đáp. Trưa là bốn giờ sau lúc tám giờ. Khi ấy, khả năng gặp ông Arthur ở quảng trường Sách là $\tfrac{12}{32}$, còn ở mỗi quảng trường kia là $\tfrac{10}{32}$. Vậy buổi trưa nên tới quảng trường Sách.

Khả năng viết thành số thì gọi là **xác suất**. Ba xác suất ấy, không số nào âm và tổng bằng $1$, làm thành một **vector xác suất**. Vector ở đây là một danh sách số xếp theo thứ tự đã định, viết thành cột. Lúc tám giờ, chín giờ và mười giờ, ba vector ấy là

$$\mathbf x_0=\begin{pmatrix}1\\0\\0\end{pmatrix},\qquad \mathbf x_1=\begin{pmatrix}1/2\\1/2\\0\end{pmatrix},\qquad \mathbf x_2=\begin{pmatrix}1/4\\1/2\\1/4\end{pmatrix}.$$

## Cả đồng xu nằm gọn trong một bảng

Quy tắc của đồng xu không bao giờ đổi, nên Alice chỉ cần ghi lại một lần. Cô lập một bảng số, tức là một ma trận, và đặt tên là $P$. Mỗi cột dành cho quảng trường ông Arthur đang đứng, và cho biết khả năng ở đó sẽ chia về đâu trong giờ tới.

![Hình 4. Ma trận P. Đọc dọc cột thứ nhất: từ Đồng Hồ, một nửa ở lại và một nửa sang Đài Phun Nước.](figs/04-vi.svg)

Cột nào cũng có tổng bằng $1$, vì giờ tới thế nào ông Arthur cũng phải ở một nơi nào đó. Nhờ vậy mà Alice không đánh rơi viên đường nào. Ma trận không có số âm và mỗi cột có tổng bằng $1$ gọi là **ma trận ngẫu nhiên**. Ngẫu nhiên là bước đi của ông Arthur, còn các con số trong bảng thì cố định.

Nhân $P$ với một vector chính là việc Alice vừa làm với bát đường: chia mỗi đống theo đúng cột của nó, rồi cộng những phần rơi vào cùng một vòng. Vậy một giờ là một phép nhân, và $k$ giờ là $k$ phép nhân:

$$\mathbf x_{k+1}=P\,\mathbf x_k,\qquad\text{do đó}\qquad \mathbf x_k=P^k\mathbf x_0.$$

## Đồng xu không ghi nhật ký

Oliver tung thử một đồng xu của mình và được bốn lần ngửa liền. Cậu quả quyết lần tới phải sấp, vì đồng xu đang nợ cậu một lần sấp.

Giáo sư Abel hỏi đồng xu ghi món nợ ấy ở đâu. Oliver lật đi lật lại. Một mặt có ông vua, mặt kia có con tàu, chẳng còn chỗ nào để ghi chép.

Đồng xu không biết những lần tung trước ra sao. Vì thế khả năng của bước tiếp theo chỉ phụ thuộc vào quảng trường ông Arthur đang đứng, còn ông đã tới đó bằng lối nào thì không quan trọng. Đó là **tính Markov**, và một cuộc đi có tính chất ấy gọi là **xích Markov**. Nhờ nó mà Alice được phép gộp mọi lối đi dẫn tới cùng một quảng trường vào chung một đống đường.

Không phải cuộc đi nào cũng thế. Thử nghĩ tới một người hay ngượng, không bao giờ quay lại ngay quảng trường mình vừa rời khỏi. Gặp ông ta ở Đài Phun Nước, ta chưa thể đoán bước tiếp theo, nếu không biết một giờ trước ông ta ở đâu. Với người này, ba đống đường là không đủ. Nhưng ta có thể chia nhỏ hơn, mỗi đống dành cho một cặp quảng trường, chẳng hạn "vừa ở Đồng Hồ, đang ở Đài Phun Nước". Khi ấy đống nào cũng biết đủ, và ông ta lại thành một xích Markov.

## Người vẫn đi, khả năng đứng yên

Sau năm giờ, ba đống đường là $11$, $10$ và $11$. trông như đã đi mệt. Alice thử đặt ba đống bằng nhau, mỗi quảng trường $\tfrac13$, rồi cho một giờ trôi qua. Chẳng có gì thay đổi.

![Hình 5. Trạng thái dừng. Mỗi quảng trường giữ lại một phần sáu, cho đi một phần sáu và nhận về một phần sáu.](figs/05-vi.svg)

Thật ra thì đống nào cũng vừa bị xáo trộn. Mỗi đống mất đi một nửa của $\tfrac13$, tức là $\tfrac16$, và nhận về $\tfrac16$ từ quảng trường đứng trước nó. Phần ra bằng phần vào. Vector xác suất $\mathbf q$ giữ được thế cân bằng ấy gọi là **trạng thái dừng**:

$$P\,\mathbf q=\mathbf q.$$

Ai đã đọc chương trước sẽ nhận ra phương trình này. Cỗ máy $P$ không đổi phương của mũi tên $\mathbf q$, cũng không kéo giãn mũi tên ấy, nên $\mathbf q$ là một vector riêng với trị riêng bằng $1$.

Nghe chữ "dừng", ta dễ tưởng chính ông Arthur sẽ nghỉ chân. Không phải vậy. Ba giờ sáng ông vẫn tung đồng xu. Chỉ có điều ta biết về ông là không thay đổi nữa. Nếu thấy lạ, hãy tưởng tượng $900$ ông Arthur với $900$ đồng xu. Ở trạng thái dừng, giờ nào mỗi quảng trường cũng có chừng $300$ ông, tuy không phải lúc nào cũng là $300$ ông ấy.

::: {.verse}
**Chiếc mũ**

| Chiếc mũ nằm trên ghế,
| Trong mũ chẳng có đầu.
| Cả quán trà ngơ ngác:
| "Giờ này ông ở đâu?"
|
| Ngửa thì ông nán lại,
| Sấp thì ông lên đường.
| Hỏi ông, ông cũng chịu,
| Chờ tung xu mới tường.
|
| "Ba giờ, tìm đâu thấy?"
| Anh bồi bàn gãi tai:
| "Ba phần, đây giữ một,
| Ngoài kia còn những hai."
:::

Anh bồi bàn hiểu lầm bát đường mất rồi. Khả năng thì chia ba được, còn ông Arthur đã tới là tới cả người.

## Hai đồng xu ở tiệm đồ chơi khăm

Có phải xích nào rồi cũng lắng xuống như thế không? Oliver có một đồng xu hai mặt đều sấp, mua để làm gì thì cậu không nói, và một đồng xu khác hai mặt đều ngửa. Cậu hình dung mình bỏ lần lượt từng đồng vào túi ông Arthur.

Với đồng hai mặt sấp, giờ nào ông Arthur cũng đi. Tám giờ ông ở Đồng Hồ, chín giờ ở Đài Phun Nước, mười giờ ở Sách, mười một giờ lại ở Đồng Hồ. Cả $32$ viên đường dính thành một cục, cứ thế chạy vòng quanh. Với đồng hai mặt ngửa, ông ở mãi nơi ông bắt đầu, và đường nằm im một chỗ.

![Hình 6. Khả năng ông Arthur ở quảng trường Đồng Hồ qua từng giờ, với ba đồng xu. Chỉ có đồng xu thật dẫn tới một phần ba.](figs/06-vi.svg)

| Đồng xu | $(\tfrac13;\ \tfrac13;\ \tfrac13)$ có giữ nguyên không? | Xuất phát ở đâu cũng tiến tới đó? | Trục trặc ở chỗ nào |
|---|---|---|---|
| Đồng xu thật | Có | Có | Không có |
| Hai mặt sấp | Có | Không | Khả năng chạy vòng, không hòa vào nhau |
| Hai mặt ngửa | Có, vector nào cũng giữ nguyên | Không | Không bao giờ quên nơi xuất phát |

Vậy một xích có thể có trạng thái dừng mà chẳng bao giờ đi tới đó. Đồng xu thật làm được điều gì mà hai đồng kia không làm được? Hãy gộp hai giờ làm một. Với xác suất $\tfrac14$, ông Arthur tung hai lần ngửa và ở lại. Với xác suất $\tfrac14$, ông tung hai lần sấp và đi hai quảng trường. Còn với xác suất $\tfrac12$, ông đi một quảng trường. Đó là ma trận $P^2$, tức là làm $P$ hai lần liền:

$$P^2=\begin{pmatrix}1/4&1/4&1/2\\1/2&1/4&1/4\\1/4&1/2&1/4\end{pmatrix}.$$

Trong $P$ còn những số $0$, trong $P^2$ thì hết. Mỗi cột là một nơi xuất phát, và cột nào cũng cho mỗi quảng trường ít nhất $\tfrac14$. Thế nghĩa là dù ông Arthur bắt đầu ở đâu, ba phần tư khả năng cũng được rải y như nhau. Chỉ một phần tư cuối cùng, phần làm cho $\tfrac14$ thành $\tfrac12$, là mỗi nơi xuất phát mỗi khác, nên phần ấy còn nhớ. Hai giờ nữa, chỉ một phần tư của phần tư ấy còn nhớ. Sau hai mươi giờ, nơi xuất phát chỉ còn ảnh hưởng một phần trong $4^{10}$, chưa tới một phần triệu.

Lập luận này không cần đến đồng xu, chỉ cần sau một số bước nào đó, nơi nào cũng có một chút khả năng. **Nếu có một lũy thừa của $P$ gồm toàn số dương thì chỉ có đúng một trạng thái dừng, và xuất phát từ đâu cũng tiến tới đó.** Xích như thế gọi là **xích chính quy**. Hai đồng xu giả thì lũy thừa nào cũng còn số $0$.

![Hình 7. Ba nơi xuất phát, một nơi đến. Sau sáu giờ, khó mà nhận ra ông Arthur đã bắt đầu từ đâu.](figs/07-vi.svg)

## Chủ nhật nên đợi ở đâu

Vậy với đồng xu thật, về lâu dài đợi ở quảng trường nào cũng như nhau. Hôm thứ Bảy, Oliver ôm mũ đợi ở quảng trường Đồng Hồ cho tới khi hết bánh ngọt, nghĩa là được một giờ. Hôm sau là Chủ nhật, ngày họp chợ sách, mà ông Arthur mê sách. Vào Chủ nhật, khi ở quảng trường Sách, ông tung hai lần và chỉ đi tiếp nếu cả hai lần đều sấp. Thành thử khả năng ông rời đi là $\tfrac14$, còn khả năng ông ở lại là $\tfrac34$. Cột thứ ba của $P$ đã khác trước, nhưng sau hai giờ, quảng trường nào cũng lại có một chút khả năng, nên xích vẫn chính quy.

Muốn tìm trạng thái dừng mới, không ai phải ngồi chờ. Ở trạng thái ấy, quảng trường nào cũng cho đi bao nhiêu thì nhận về bấy nhiêu. Ba quảng trường lại nối nhau thành vòng, nên ba dòng chảy giữa chúng phải bằng nhau. Đồng Hồ cho đi một nửa, Đài Phun Nước cho đi một nửa, còn quảng trường Sách chỉ cho đi một phần tư. Muốn góp được dòng chảy bằng hai nơi kia, đống đường ở quảng trường Sách phải to gấp đôi. Ba đống theo tỉ lệ $1:1:2$, mà tổng bằng $1$, nên

$$\mathbf q=\begin{pmatrix}1/4\\1/4\\1/2\end{pmatrix}.$$

![Hình 8. Ngày Chủ nhật. Ba dòng chảy bằng nhau, nên quảng trường chậm nhất giữ đống to nhất.](figs/08-vi.svg)

Vậy là đi được vài giờ, khả năng ông Arthur ở quảng trường Sách đã gần bằng một nửa. Oliver mang mũ tới đó, ngồi lên một chồng tập bản đồ, và đến hai giờ hai mươi chiều thì đội được mũ lên đúng đầu chủ nó. Không may thì cậu còn phải đợi lâu hơn, vì về giờ giấc, ma trận chẳng nói gì.

Hễ có thứ gì thay đổi ngẫu nhiên, bước sau chỉ tùy chỗ đang đứng, mà xác suất trước sau không đổi, thì phương trình $P\mathbf q=\mathbf q$ dùng được.

| Cái gì chuyển động | Những nơi có thể ở | Trạng thái dừng cho biết |
|---|---|---|
| Thời tiết | Nắng, nhiều mây, mưa | Một năm có bao nhiêu ngày mưa |
| Một cỗ máy | Chạy tốt, hỏng | Máy chạy được bao nhiêu phần thời gian |
| Các gia đình | Thành phố, nông thôn | Về lâu dài mỗi nơi có bao nhiêu người ở |
| Chữ cái trong một bài văn | Nguyên âm, phụ âm | Nguyên âm xuất hiện thường tới mức nào |

## Con đường đã đi

![Hình 9. Từ một đồng xu đến một chỗ đợi tốt. Muốn tới trạng thái dừng, phải có điều kiện ghi ở ô đứng trước.](figs/09-vi.svg)

Lúc chia tay, ông Arthur ngả mũ chào, vì bây giờ ông đã có mũ để ngả. Alice viết lên khăn trải bàn:

::: {.verse}
**Ba đống đường**

| Ông đi đâu, chẳng ai hay,
| Đường chia ba đống, đặt ngay giữa bàn.
| Nửa đi, nửa ở, khẽ khàng,
| Cộng vào vẫn đủ, rõ ràng từng viên.
| Đồng xu vốn tính hay quên,
| Chỉ trông nơi đứng, chẳng phiền lối xưa.
| Phần vào vừa khớp phần đưa,
| Phần thì đứng đó, người chưa dừng chân.
| Gặp xu hai sấp, khỏi phân:
| Đường lăn một cục, xoay vần chẳng tan.
:::

Cô đọc cho ông chủ sạp sách nghe. Ông khen hay, nhưng tiếc là sẽ chẳng ai biết đến, trừ khi có người quan trọng giới thiệu. Alice hỏi làm thế nào để thành người quan trọng. "Thì được người quan trọng giới thiệu," ông đáp. Quảng trường đã biết chuyền cho nhau phần khả năng của mình, vậy con người có chuyền cho nhau tiếng tăm được không?

## Bí mật toán học

> **Vector xác suất** là một cột số không âm có tổng bằng $1$. **Ma trận ngẫu nhiên** $P$ là ma trận vuông có mỗi cột là một vector xác suất. Số ở hàng $i$, cột $j$ là xác suất đi từ nơi $j$ đến nơi $i$ trong một bước.
>
> **Xích Markov:** $\mathbf x_{k+1}=P\mathbf x_k$, nên $\mathbf x_k=P^k\mathbf x_0$.
>
> **Trạng thái dừng** (còn gọi là phân bố dừng): vector xác suất $\mathbf q$ thỏa mãn $P\mathbf q=\mathbf q$. Ma trận ngẫu nhiên nào cũng có ít nhất một trạng thái dừng.
>
> **Xích chính quy:** nếu mọi số trong một lũy thừa $P^m$ nào đó đều dương thì chỉ có một trạng thái dừng $\mathbf q$, và $P^k\mathbf x_0$ tiến tới $\mathbf q$ với mọi vector xác suất $\mathbf x_0$.

$P^k$ đọc là "làm $P$, $k$ lần liền". Số nhỏ viết dưới $\mathbf x$ đếm số giờ. Khi các nơi không nối nhau thành vòng, muốn tìm $\mathbf q$ thì giải hệ $(P-I)\mathbf q=\mathbf 0$ như ở Chương 2, rồi chọn nghiệm có tổng bằng $1$. Các trị riêng còn lại cho biết nơi xuất phát bị quên nhanh hay chậm. Với đồng xu của ông Arthur, cả hai trị riêng ấy có độ lớn $\tfrac12$. Điều này khớp với bát đường: sau hai giờ, phần còn nhớ là $\tfrac12\cdot\tfrac12=\tfrac14$. Nhiều sách viết chính ma trận này theo hàng, tức là mỗi hàng có tổng bằng $1$, nên khi mở một cuốn sách mới, hãy xem bảng của họ đọc theo chiều nào.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Vector xác suất | 32 viên đường trong ba vòng tròn | Nói rõ điều ta biết khi chưa chắc chắn |
| Ma trận ngẫu nhiên | Một cột chia một đống đường | Ghi cả quy tắc đi vào một bảng |
| Lũy thừa $P^k$ | Mọi đống cùng dời, k lần | Nhìn trước nhiều bước mà không cần vẽ cây |
| Tính Markov | Đồng xu không có nhật ký | Biết khi nào mỗi nơi chỉ cần một đống |
| Trạng thái dừng | Dòng ra bằng dòng vào | Nói được chuyện lâu dài |
| Xích chính quy | Vòng nào cũng có đường | Chắc chắn nơi xuất phát sẽ bị quên |

## Thử nghĩ xem

1. Ông Arthur mệt nên ở quảng trường nào cũng tung hai lần, chỉ đi khi cả hai lần đều sấp. Vậy ở đâu ông cũng ở lại với khả năng $\tfrac34$. Về lâu dài ông ở đâu? Có gì khác trước?
2. Vì sao cột thứ ba của $P$ không thể là $(\tfrac12;\ \tfrac12;\ \tfrac12)$?
3. Có hai chiếc mũ bị bỏ quên: một của ông Arthur với đồng xu thật, một của người có đồng xu hai mặt sấp. Một tuần sau, biết chỗ xuất phát của ai thì vẫn giúp ta tìm ra người ấy?

::: {.answers}
**Lời giải.** 1. Vẫn là một phần ba cho mỗi quảng trường, vì khi ba đống bằng nhau thì ba dòng chảy lại bằng nhau. Nhưng mỗi giờ chỉ có một phần tư mỗi đống dời đi, nên phải lâu hơn mới quên được nơi xuất phát. 2. Cột ấy có tổng bằng $\tfrac32$. Một ông Arthur ở quảng trường Sách, một giờ sau sẽ thành một ông rưỡi. 3. Với người có đồng xu hai mặt sấp. Biết nơi xuất phát rồi đếm số giờ là biết đúng ông ta đang ở đâu. Còn với ông Arthur, một tuần có $168$ giờ, và nơi xuất phát không còn cho ta biết điều gì đo được nữa.
:::

## Ghi chú lịch sử

**Markov đếm chữ trong một cuốn tiểu thuyết thơ.** Ngày 23 tháng 1 năm 1913, A. A. Markov đọc một bài giảng tại Viện Hàn lâm Khoa học ở Saint Petersburg. Ông đã lấy 20 000 chữ cái trong *Evgeny Onegin* của Pushkin, chép chúng vào những ô vuông mười hàng mười cột, và đếm được 8638 nguyên âm. Sau một nguyên âm, chữ tiếp theo lại là nguyên âm với xác suất khoảng $0{,}128$. Sau một phụ âm, con số ấy là khoảng $0{,}663$. Vậy các chữ cái không giống những lần tung cùng một đồng xu: chữ sau phụ thuộc vào chữ đứng ngay trước, cũng như quảng trường kế tiếp của ông Arthur phụ thuộc vào nơi ông đang đứng.

*Nguồn: A. A. Markov, "An Example of Statistical Investigation of the Text Eugene Onegin Concerning the Connection of Samples in Chains", 1913, bản dịch của G. Custance và D. Link, Science in Context 19, 2006.*

**Lễ kỷ niệm một định luật.** Năm 1913, hoàng gia Nga ăn mừng 300 năm trị vì. Markov không tán thành, bèn tự tổ chức một lễ kỷ niệm riêng: 200 năm luật số lớn. Luật ấy nói rằng khi đếm đủ nhiều, tỉ lệ đếm được sẽ tiến gần đến xác suất. Nhờ nó, ta được phép nói đến $900$ ông Arthur thay cho một ông.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Andrei Andreyevich Markov", MacTutor History of Mathematics.*

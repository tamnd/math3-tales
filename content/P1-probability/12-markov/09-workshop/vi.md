---
title: Tờ phiếu ghi bằng mực
form: 2
quote: "Cả đời tôi chỉ nói có lẽ. Chưa một ai dừng lại hỏi tôi, có lẽ là bao nhiêu phần."
by: "Tấm biển ở cổng"
---

Thứ Hai nào bác bán sữa cũng đi ghi phiếu đặt sữa cho cả tuần, và bác ghi bằng mực. Vậy nên hôm sau ngày sương tan, bác đứng ở chiếu nghỉ dưới cái cồng, bút cầm sẵn, đợi mọi người bảo cho biết ba tối tới phải đặt bát sữa ở những đâu.

Lần này họ không còn mù mờ như trước. Chủ nhật có một dấu chân ở khu vườn, còn sáng nay bà Murloda nhìn qua ống nhòm thấy một dấu mới, ở quán trà. "Thế thì lại khu vườn, ba tối liền ạ," Alice nói. "Cách ấy tốt nhất mà." Nhưng càng về cuối câu cô bé nói càng chậm.

Từ trong bếp vọng ra tiếng Oliver, vẫn còn nguyên chậu bát phải rửa. Cậu nói với ra, át cả tiếng nước, rằng lần này cậu lại càng phải chạy theo con cọp.

Bác bán sữa ngồi xuống bậc thang trên cùng. Cả ngày hôm ấy họ ở trên tháp, với một tấm bản đồ, một bộ bài và một đồng xu. Trang này kể lại những việc họ đã làm, để bạn cũng làm được.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: ba bát sữa sau một dấu chân

Trong truyện 12.8 không ai biết dấu chân nào, và ba tối liền ở khu vườn là cách tốt nhất trong cả 125 cách đặt. Bây giờ dấu chân cuối cùng nằm ở quán trà. Vậy đêm nay con cọp ở khu vườn, gác diều hoặc bến phà, mỗi nơi với xác suất $\frac13$. *Nên đặt bát sữa ở ba nơi nào để xác suất gặp con cọp ít nhất một lần là lớn nhất?* Phải chọn cả ba nơi ngay hôm nay, và được chọn một nơi nhiều lần. Hãy viết ra cách đặt của bạn, đoán luôn xác suất, rồi mới đọc tiếp.

Trên màn hình, bạn chọn ba nơi rồi bấm nút thứ nhất. Nút thứ hai thả 1000 con cọp giấy đi theo quy tắc và đếm xem bao nhiêu con gặp bát sữa. Con số đếm được chỉ là ước lượng, dễ lệch chừng 30 con so với số đúng. Lần nào mở trang, dãy số ngẫu nhiên cũng bắt đầu từ cùng một chỗ, nên nếu chọn cùng ba nơi thì lần đếm đầu tiên của bạn giống hệt của mọi bạn đọc khác.

::: {.play #three-bowls}
![Hình 1. Dấu chân cọp đánh dấu nơi cuối cùng nhìn thấy, các con số là bát sữa của từng tối. Thanh bên dưới cho biết khả năng con cọp gặp bát thứ nhất, thứ hai hay thứ ba trước tiên, nếu cả ba tối đều đặt ở khu vườn.](figs/01-vi.svg)

*Làm trên giấy:* tưởng tượng có 216 hạt đậu, đặt khu vườn, gác diều, bến phà mỗi nơi 72 hạt. Mỗi tối, bát sữa lấy đi những hạt nằm đúng chỗ của nó. Những hạt còn lại đi tiếp trong đêm. Từ khu vườn, một nửa ở lại, mỗi nơi khác nhận một phần tám. Từ một nơi bất kỳ trên vòng, một phần ba về khu vườn, một phần ba sang mỗi nơi kề bên. Nếu cả ba tối đều ở khu vườn thì bát sữa lấy được $72$, rồi $48$, rồi $32$ hạt, tổng cộng $152$ trong $216$ hạt, và $\frac{152}{216}=\frac{19}{27}\approx0{,}704$. Có cách tốt hơn. Bạn sẽ đổi tối nào?
:::

Nếu bạn thích nhìn tận mắt một con cọp đi, hãy lấy một cái khuy áo, một đồng xu và một con xúc xắc. Trên vòng thì xúc xắc quyết định: ra 1 hoặc 2, con cọp về khu vườn; ra 3 hoặc 4, sang nơi kề bên này; ra 5 hoặc 6, sang nơi kề bên kia. Ở khu vườn thì đồng xu quyết định: ngửa là ở lại. Nếu sấp, tung thêm hai lần nữa, vì hai lần tung có bốn kết quả, mỗi kết quả ứng với một nơi trên vòng. Cho hai mươi con cọp đi, mỗi con ba đêm, rồi đếm xem bao nhiêu con gặp bát sữa của bạn.

### Thí nghiệm thứ hai: bộ bài hay quên

Bạn cần một bộ bài 52 lá và hai hạt đậu khác màu. Xáo bài thật kỹ rồi xếp ngửa tất cả thành một hàng dài. (Hết chỗ thì xuống dòng, như các dòng trong một cuốn sách.)

Hạt đậu tự biết đi dọc hàng bài. Nó xem lá bài dưới chân ghi số mấy thì tiến lên bấy nhiêu lá. Con át tính là 1, còn J, Q, K đều tính là 5. Khi không còn đủ bài cho bước kế tiếp thì hạt đậu dừng.

Đặt một hạt lên lá thứ nhất, hạt kia lên lá thứ sáu. Cho từng hạt đi đến khi dừng. Rồi xáo bài, làm lại từ đầu. *Trong 100 hàng bài, có bao nhiêu hàng mà hai hạt dừng ở cùng một lá?* Hãy đoán trước, rồi thử mười hàng.

![Hình 2. Một hàng 52 lá bài, đọc như đọc sách. Một hạt đậu nằm trên lá thứ 1, hạt kia trên lá thứ 6. Bạn hãy cho cả hai đi.](figs/02-vi.svg)

Nếu không có sẵn bộ bài, bạn dùng hàng bài trong hình và hai cây bút chì. Đi xong từ lá 1 và lá 6 rồi thì thử bắt đầu từ lá 2, lá 3, cho đến lá 10.

Hai hạt đậu này bạn đã gặp rồi. Trong truyện 12.7, hai con cọp giấy vừa gặp nhau là được phép đi chung. Ở đây hai hạt đậu tự làm như thế. Bước kế tiếp chỉ tùy vào lá bài dưới chân hạt đậu, không tùy vào đường nó đã đi. Cho nên chỉ cần một lần hai hạt cùng chạm một lá, từ đó trở đi chúng chạm đúng những lá như nhau.

Bây giờ đổi một điều. Cho J, Q, K tính là 10. Hai hạt sẽ dừng ở cùng một lá nhiều hơn hay ít hơn? Hãy nói lý do trước khi thử.

### Thí nghiệm thứ ba: đồng xu và lòng kiên nhẫn

Bạn cần một đồng xu, một hạt đậu và một dãy đèn đường vẽ trên băng giấy. Hạt đậu đóng vai con bướm của truyện 12.5. Nó xuất phát từ ngọn đèn nhà mình, mỗi lần tung xu lại bay sang ngọn đèn kế bên, ngửa thì sang phải, sấp thì sang trái. Đếm số lần tung cho đến khi nó về nhà. Đó là một lượt thử.

Chắc chắn hạt đậu sẽ về, nhưng chưa chắc bạn đã có chừng ấy thời gian. Vì vậy hãy định trước mình kiên nhẫn đến đâu. Nếu sau 64 lần tung mà hạt đậu chưa về thì thôi, và ghi số 64.

Làm hai mươi lượt, rồi lấy trung bình của hai mươi con số.

![Hình 3. Hai mươi lượt thử do máy tính làm bằng số ngẫu nhiên. Vạch càng dài thì lượt ấy càng lâu. Ở vạch đỏ, lòng kiên nhẫn đã hết sau 64 lần tung.](figs/03-vi.svg)

Trong hình, mười bốn trong hai mươi lượt chỉ cần nhiều nhất bốn lần tung. Nhưng có một lượt kéo dài đến lúc hết kiên nhẫn, và trung bình là $9{,}5$. Câu hỏi là thế này. *Nếu bạn kiên nhẫn gấp bốn lần, tức là sau 256 lần tung mới bỏ cuộc, thì trung bình của rất nhiều lượt thử sẽ ra sao?* Gần như cũ, gấp đôi, hay gấp bốn?

## Câu đố

1. Trong bốn câu sau, câu nào đúng? (a) Con cọp không có trí nhớ, nên các đêm của nó độc lập với nhau. (b) Sau một trận sương dài, năm xác suất hầu như không đổi nữa, nên con cọp hầu như không đi nữa. (c) Trong một cuộc đi dài vô tận, tỉ lệ số đêm ở khu vườn tiến tới $\frac25$ với xác suất 1, dù cuộc đi bắt đầu ở đâu. (d) Con cọp thiếc trên đồng hồ có những trọng lượng đứng yên, nên nó quên chỗ xuất phát.
2. Bữa sáng bà Murloda uống trà hoặc ca cao. Sau một sáng uống trà, hôm sau bà lại uống trà với xác suất $\frac23$, nếu không thì uống ca cao. Sau một sáng uống ca cao, hôm sau bao giờ cũng là trà. Hôm nay bà uống ca cao. Xác suất để hai ngày nữa bà uống ca cao là bao nhiêu? Ba ngày nữa thì sao? Từ lần ca cao này đến lần ca cao sau trung bình mấy buổi sáng?
3. Bây giờ bác đánh xe chạy những vòng 3 phố và những vòng 5 phố, theo thứ tự nào cũng được. Sau bao nhiêu phố thì bác không thể nào đang ở nhà ga? Chu kỳ là mấy?
4. Bạn tung một đồng xu cân đối cho đến khi ra ngửa rồi sấp ngay sau đó. Trong truyện 12.4, muốn có hai lần ngửa liền nhau phải tung trung bình 6 lần. Đợi ngửa rồi sấp có lâu như thế không?
5. Một người thư ký lười chép lại cuốn sổ dấu chân. Mỗi buổi sáng anh chỉ ghi "quán trà" hoặc "nơi khác". Bản chép ấy có còn là một xích Markov không? Hãy so sánh hai buổi sáng mà chữ cuối cùng đều là "nơi khác". Trước buổi thứ nhất, anh đã ghi "quán trà". Trước buổi thứ hai, anh đã ghi "quán trà, nơi khác".
6. Một quân mã đứng một mình ở góc bàn cờ vua. Mỗi nước, nó chọn một trong các bước nhảy có thể, bước nào cũng với xác suất như nhau. Trung bình sau bao nhiêu nước thì nó trở lại góc ấy? (Quân mã đến được mọi ô. Sáu ngôi làng ở cuối truyện 12.8 sẽ giúp bạn.) Nếu là quân vua thì bao lâu, quân xe thì bao lâu?
7. Một con phố có 11 ngọn đèn, đánh số từ 0 đến 10, hai đầu phố đều có tường chắn. Từ đèn 0 con bướm luôn bay sang đèn 1, từ đèn 10 luôn bay sang đèn 9, còn từ mỗi đèn ở giữa thì bay sang mỗi bên với xác suất $\frac12$. Từ đèn 0 trở về đèn 0 trung bình mất bao nhiêu lượt bay? Phố dài thêm mãi thì sao?
8. (Khó.) Sáng nào bác bán sữa cũng leo lên tháp, xem dấu chân, rồi mới chọn nơi đặt bát sữa cho tối đó. Sáng nay dấu chân ở quán trà. Xác suất lớn nhất để gặp con cọp trong ba tối bây giờ là bao nhiêu? Hãy bắt đầu với một tối, rồi đến hai tối. Công leo thang như thế đáng giá bao nhiêu?

::: {.answers}
**Lời giải.**

1. Chỉ câu (c) đúng. (a) Đêm nay ra sao còn tùy đêm qua con cọp ở đâu, nên các đêm không độc lập. (b) Các xác suất đứng yên, còn con cọp thì không. (d) Con cọp thiếc có chu kỳ 2. Trọng lượng của nó đứng yên, nhưng chỉ cần biết số buổi sáng đã qua là chẵn hay lẻ thì biết nó có thể ở những cửa nào, và điều đó không bao giờ bị quên.
2. Ngày mai chắc chắn là trà, nên hai ngày nữa là ca cao với xác suất $\frac13$, là trà với xác suất $\frac23$. Ba ngày nữa là ca cao với xác suất $\frac23\cdot\frac13=\frac29$. Hai dòng chảy phải bằng nhau: một phần ba số sáng uống trà chuyển sang ca cao, còn mọi sáng uống ca cao đều chuyển sang trà. Vậy trà có trọng lượng $\frac34$, ca cao $\frac14$, và từ lần ca cao này đến lần sau trung bình 4 buổi sáng.
3. Sau 1, 2, 4 và 7 phố. Các số $8=3+5$, $9=3+3+3$ và $10=5+5$ đều được, rồi thêm từng vòng 3 phố thì được mọi số lớn hơn. Chu kỳ là 1, dù sau 1 phố bác không thể đã về tới ga.
4. Không, trung bình chỉ 4 lần tung. Đợi mặt ngửa đầu tiên trung bình 2 lần. Từ đó đợi mặt sấp đầu tiên thêm 2 lần nữa. Trong lúc đợi mà ra thêm mặt ngửa thì cũng chẳng mất gì. Còn khi đợi hai lần ngửa liền nhau, mỗi mặt sấp lại bắt bạn làm lại từ đầu.
5. Không. Sau "quán trà, nơi khác", con cọp ở khu vườn, gác diều hoặc bến phà, mỗi nơi $\frac13$, nên hôm sau là quán trà với xác suất $\frac13\cdot\frac18+\frac13\cdot\frac13+\frac13\cdot\frac13=\frac{19}{72}\approx0{,}26$. Sau "quán trà, nơi khác, nơi khác", con cọp hay ở vườn quả, mà từ đó trong một đêm không tới được quán trà. Lúc ấy xác suất chỉ còn $\frac{11}{106}\approx0{,}10$. Vậy chỉ biết chữ "nơi khác" cuối cùng thì chưa đủ, chữ đứng trước nó cũng có ảnh hưởng.
6. Giống như các ngôi làng, trọng lượng của một ô là số nước đi từ ô ấy chia cho tổng của tất cả các ô. Với quân mã, tổng ấy là $4\cdot2+8\cdot3+20\cdot4+16\cdot6+16\cdot8=336$, còn ô góc có 2 nước. Vậy trung bình sau $\frac{336}2=168$ nước nó mới trở lại. Với quân vua, tổng là $4\cdot3+24\cdot5+36\cdot8=420$, được $\frac{420}3=140$ nước. Quân xe đứng ở ô nào cũng có 14 nước, nên cả 64 ô có trọng lượng bằng nhau, và phải mất 64 nước.
7. Lại đếm số đường: mỗi đầu phố có 1 đường, mỗi đèn trong chín đèn còn lại có 2 đường, tổng cộng 20. Trọng lượng của đèn 0 là $\frac1{20}$, nên trung bình mất 20 lượt bay. Nếu các đèn đánh số từ 0 đến $N$ thì mất $2N$ lượt. Phố dài thêm mãi thì số này cũng lớn mãi, và điều đó khớp với truyện 12.5: trên con phố vô tận, con bướm chắc chắn trở về, nhưng thời gian trung bình là vô hạn.
8. Khi chỉ còn một tối, xác suất lớn nhất là $\frac12$ nếu dấu chân ở khu vườn, là $\frac13$ nếu dấu chân ở một nơi trên vòng. Khi còn hai tối, sau dấu chân ở khu vườn thì đặt bát ở khu vườn: $\frac12+\frac12\cdot\frac13=\frac23$. Sau dấu chân trên vòng thì đặt bát ở một nơi kề bên. Nếu trượt, con cọp đang ở khu vườn hoặc ở nơi kề bên kia: $\frac13+\frac13\cdot\frac12+\frac13\cdot\frac13=\frac{11}{18}$. Nếu đặt ở khu vườn thì chỉ được $\frac13+\frac23\cdot\frac13=\frac59$. Còn ba tối thì cũng bắt đầu ở một nơi kề bên: $\frac13+\frac13\cdot\frac23+\frac13\cdot\frac{11}{18}=\frac{41}{54}\approx0{,}759$. Cách tốt nhất khi không leo thang được $\frac{20}{27}=\frac{40}{54}$. Vậy bao nhiêu công leo thang chỉ đáng giá $\frac1{54}$.

*Ba bát sữa.* Có bốn cách tốt nhất, cả bốn đều có xác suất $\frac{20}{27}\approx0{,}741$: gác diều, khu vườn, khu vườn; bến phà, khu vườn, khu vườn; khu vườn, quán trà, khu vườn; khu vườn, vườn quả, khu vườn. Trong 216 hạt đậu, cách đầu lấy được $72$, $60$ và $28$ hạt, cách thứ ba lấy được $72$, $48$ và $40$ hạt. Đêm nay khu vườn không hơn gì gác diều hay bến phà. Tối nay đặt bát ở gác diều thì vẫn lấy được bấy nhiêu hạt, mà đống đậu ở khu vườn còn nguyên, và ngày mai một nửa đống ấy vẫn nằm đó. Nếu dấu chân cuối cùng ở khu vườn, hoặc không ai biết dấu chân nào, thì ba tối liền ở khu vườn là cách tốt nhất duy nhất, với $\frac79$ và $\frac{11}{15}$.

*Bộ bài.* Máy tính xếp 10 000 hàng bài. Trong 8749 hàng, hai hạt dừng ở cùng một lá, tức là khoảng 87 trên 100. Đây là ước lượng, nhưng với nhiều hàng như vậy thì hiếm khi lệch quá một phần trăm. Một phép tính thô cho thấy con số ấy từ đâu ra. Cả 52 lá bài cộng lại được 280, nên mỗi bước dài khoảng 5,4 lá, và cứ khoảng 5,4 lá thì có một lá bị hạt đậu chạm vào. Mỗi lần hạt kia đặt chân xuống, nó trượt những lá đã bị chạm với xác suất khoảng $1-\frac1{5{,}4}$. Mỗi hạt đi khoảng chín bước, mà $\left(1-\frac1{5{,}4}\right)^9\approx0{,}16$. Vậy hai hạt gặp nhau trong khoảng 84 trên 100 hàng. Nếu J, Q, K tính là 10 thì bước dài hơn, mỗi hạt chạm ít lá hơn. Lúc ấy máy tính chỉ đếm được 6896 trên 10 000 hàng. Trong hàng bài ở hình, hai hạt gặp nhau ở lá 24 và dừng ở lá 50. Những hạt bắt đầu từ lá 2 đến lá 10 cũng vậy. Không phải hàng nào cũng chiều bạn như thế: trong 10 000 hàng của máy tính, có 5862 hàng mà cả mười chỗ bắt đầu đều dừng ở cùng một lá.

![Hình 4. Hai đường đi qua hàng bài. Từ lá 24 trở đi chỉ còn một đường.](figs/04-vi.svg)

*Lòng kiên nhẫn.* Trung bình lớn gần gấp đôi. Từ các xác suất của truyện 12.5 tính được những số trung bình chính xác:

| Bỏ cuộc sau | 4 | 16 | 64 | 256 | 1024 lần tung |
|---|:---:|:---:|:---:|:---:|:---:|
| số lần tung trung bình | 3 | 6,3 | 12,7 | 25,5 | 51,1 |

Khi bỏ cuộc sau 64 lần tung, khoảng một phần mười số lượt còn dở dang, và mỗi lượt như thế tính 64. Riêng chúng đã chiếm khoảng một nửa số trung bình. Càng kiên nhẫn thì càng ít lượt dở dang, nhưng mỗi lượt lại tính nhiều hơn. Vì vậy số trung bình không bao giờ chịu yên, và đó là cách dùng một đồng xu để thấy được một trung bình vô hạn.
:::

## Sổ tay của cả chương

Trời sẩm tối, Alice chép cả chương vào một trang trong cuốn sổ dấu chân. Bà Murloda cho cô trang ấy với một điều kiện: không được vẽ cọp lên đó.

| Truyện | Câu hỏi | Viết ra điều gì | Cẩn thận |
|---|---|---|---|
| 12.1 Cuốn sổ | Dấu chân cuối cùng nói lên điều gì? | Một bảng, mỗi nơi một hàng | Biết hiện tại rồi thì quá khứ không thêm gì. Nhưng các đêm vẫn không độc lập |
| 12.2 Ghế băng | Sau $n$ đêm nó ở đâu? | Bảng nhân với chính nó, $P^n$ | Phải cộng qua các nơi ở giữa, không bình phương từng ô |
| 12.3 Đồng hồ | Nó có tới được khắp nơi, và khi nào? | Các lớp và chu kỳ | Chu kỳ là ước chung lớn nhất của độ dài mọi đường về, không phải đường về ngắn nhất |
| 12.4 Cô giáo | Phải đợi bao lâu? | Một bước, rồi trung bình của các thời gian sau bước đó | Có nhiều nghiệm thì lấy nghiệm nhỏ nhất không âm |
| 12.5 Con bướm | Nó có trở lại không? | Số lần trở về trung bình | Chắc chắn trở về mà thời gian trung bình vẫn có thể vô hạn |
| 12.6 Hạt đậu | Qua một đêm, điều gì không đổi? | Năm trọng lượng, $\pi P=\pi$ | Có nhiều lớp đóng thì có nhiều đáp án |
| 12.7 Sương mù | Chỗ xuất phát có bị quên không? | Hai cuộc đi nhập làm một | Phải tới được khắp nơi và không có nhịp |
| 12.8 Bát sữa | Một cuộc đi dài cho thấy gì? | Tỉ lệ của mỗi nơi tiến tới trọng lượng của nó | Cách tốt nhất còn tùy mình biết những gì |

Dưới bảng, cô viết một câu chung cho cả tám truyện: nhìn chỗ nó đứng, đi một bước, rồi hỏi lại đúng câu hỏi cũ.

::: {.verse}
**Dấu chân nói gì**

| Đêm qua cọp ở nơi nào,
| sáng nay dấu mới in vào sổ đây.
| Đêm nay nhìn dấu hôm nay,
| chuyện xưa có kể, có thay đổi gì?
| Hai con gặp giữa lối đi,
| từ đây chung bước, hỏi chi chỗ đầu.
| Năm phần đứng đó từ lâu,
| cọp thì vẫn dạo, đêm sâu một mình.
:::

Bác bán sữa ghi "gác diều, khu vườn, khu vườn" rồi thổi cho khô mực. Oliver từ bếp đi ra, hai ống tay áo ướt sũng. Cậu đã đòi chạy, và lần này chạy thì tốt hơn thật, hơn đúng $\frac1{27}$. Cậu hỏi chừng ấy có được trừ vào chậu bát không. Bà Murloda nhìn 27 cái chén còn trong chậu, và bớt cho cậu một cái.

## Cánh cửa tiếp theo

Gần chín giờ tối, họ nghe có người đi lên cầu thang, cứ mười bậc lại dừng một lần để thở. Đó là ông Bodmur, chủ khách sạn. Một vị khách của ông ở lại cả tháng và muốn biết trong ba mươi đêm ấy, con cọp có lần nào ở khu vườn ba đêm liền không. Đến giờ thì cả phòng ăn sáng đã đánh cuộc với nhau về chuyện này.

Alice bắt đầu nghĩ đến một cái bảng lớn hơn, có thêm một hàng cho "đêm thứ hai ở khu vườn". Ông Bodmur lắc đầu. Ông bảo ông không muốn tính, ông muốn nhìn. Rồi ông lấy con cọp giấy trên giá xuống, dựng nó lên chỗ quán trà trên tấm bản đồ, và hỏi mượn đồng xu với con xúc xắc.

![Hình 5. Con cọp giấy trên tấm bản đồ, với một đồng xu và một con xúc xắc.](figs/05-vi.svg)

Một giờ sau, con cọp giấy đã sống qua hai tháng, còn ngón tay cái của ông Bodmur thì mỏi nhừ. Tháng thứ nhất nó có ở khu vườn ba đêm liền, tháng thứ hai thì không. Vậy ông biết nói gì với vị khách?

Phải có thật nhiều tháng, và một ngón tay cái không biết mỏi. Quy tắc của cuộc đi thì họ đã biết. Có thể để nó đi một nghìn lần trên giấy không? Và kết quả ra thế nào thì tin được đến đâu?

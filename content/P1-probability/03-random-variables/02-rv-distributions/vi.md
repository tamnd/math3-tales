---
title: Cùng phân phối, khác câu chuyện
form: 2
quote: Khách nào tôi cũng nhận ra qua bàn chân. Sạch nhất là chân của những vị không có mặt.
by: Cậu bé cọ ván cầu
---

Sáu giờ sáng, người lái đò cúi chào hai hành khách không hề có mặt và trao cho mỗi vị một chiếc đệm khô. Rồi ông gọi to "KÍNH CHÀO QUÝ KHÁCH!" với băng ghế trống, lịch sự chờ một lát xem có ai đáp không, và chống đò rời bến.

"Tập dượt đấy," ông bảo khi trông thấy Oliver, và cũng nói to như mọi lời khác. Chuyến trưa phải trôi chảy, nên sáng nào ông cũng tập trước. Tập với mấy hành khách? Việc đó do một chiếc hộp thiếc cũ, xưa đựng trà, quyết định. Trong hộp có tám tờ vé ghi các số 0, 1, 1, 1, 2, 2, 2 và 3. Ông rút một tờ, xem số, bỏ lại vào hộp, rồi ôm ra đò đúng chừng ấy chiếc đệm.

Oliver cho như thế là gian. Trên vé chẳng có bà thợ giặt, chẳng có ông chỉnh đàn, cũng chẳng có con ngỗng nào. Một cái hộp đựng trà thì biết gì về chuyến trưa?

## Tám túi cát

Hôm trước mọi người làm một việc, và chiếc hộp từ đó mà ra. Chuyến trưa có thể có bà thợ giặt, ông chỉnh đàn và bà dắt hai con ngỗng. Mỗi người đi với xác suất $\tfrac12$, chẳng ai hỏi ai, nên có tám câu chuyện, mỗi câu chuyện có xác suất $\tfrac18$. Với mỗi câu chuyện, người lái đò đếm số hành khách.

Alice đong tám túi cát nhỏ nặng bằng nhau, đặt lên mỗi tấm thẻ câu chuyện một túi. Tất cả gộp lại là toàn bộ xác suất, nên mỗi túi là một phần tám. Rồi cô đọc con số của tấm thẻ và mang túi cát từ thẻ sang chiếc kệ, đặt đúng chỗ có con số ấy. Cô làm tám lần như vậy.

![Hình 1. Mỗi túi cát rời câu chuyện của mình và đi tới con số của câu chuyện. Cuối cùng, chỗ số 0 có một túi, chỗ số 1 có ba, chỗ số 2 có ba và chỗ số 3 có một.](figs/01-vi.svg)

Khi túi cuối cùng đã sang kệ, cô làm một việc thật liều. Cô bỏ cả tập thẻ vào bếp lò. Từ giờ chiếc kệ phải tự trả lời một mình.

Vậy mà không thiếu thứ gì. "Đúng hai hành khách?" Ba túi, $\tfrac38$. "Không quá một?" Một túi với ba túi nữa, $\tfrac48$. "Nhiều hơn nửa hành khách và không quá hai người rưỡi?" Câu này là của Oliver, cậu muốn làm khó chiếc kệ. Nhưng giữa nửa người và hai người rưỡi có sáu túi cát, và câu trả lời là $\tfrac68$.

![Hình 2. Khúc nào trên kệ cũng có xác suất: đó là phần cát nằm trong khúc ấy.](figs/02-vi.svg)

Chiếc kệ cùng với các túi cát trên đó gọi là **phân phối** của số hành khách. Phân phối cho biết trong mỗi tập hợp số có bao nhiêu phần xác suất. Còn đằng sau một con số là câu chuyện nào thì phân phối không nói.

## Hàng khách buổi tối

Buổi tối có một chuyến đò khác, không có bà thợ giặt. Ông thợ bánh mì sai mấy cậu học việc mang bánh sang bờ bên kia. Sai mấy cậu thì chẳng liên quan gì đến số bánh. Ông vốn không sao quyết định nổi, nên mỗi tối rút một trong tám lá bài rồi cứ thế mà làm: 0, 1, 1, 1, 2, 2, 2, 3.

Vậy buổi tối cũng có tám câu chuyện, nhưng trong đó chẳng có phố xá hay ngỗng nào, chỉ có một cỗ bài. Alice lấy tám túi cát mới, mỗi túi cho một lá bài của ông thợ bánh, rồi mang sang chiếc kệ thứ hai.

![Hình 3. Hai loại câu chuyện khác hẳn nhau, và hai chiếc kệ không ai phân biệt nổi.](figs/03-vi.svg)

| Số hành khách | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Xác suất buổi trưa | 1/8 | 3/8 | 3/8 | 1/8 |
| Xác suất buổi tối | 1/8 | 3/8 | 3/8 | 1/8 |

Người ta nói: hai con số ấy **có cùng phân phối**. Với người lái đò, đó là tin mừng. Một chiếc hộp đủ dùng cho cả hai buổi tập.

## Oliver đỡ phải đi một chuyến

Oliver rút ra một kết luận. Hai thứ có cùng một bảng thì là cùng một thứ. Vậy ai biết chuyến trưa thì cũng biết chuyến tối, khỏi cần xuống bến mà đếm. Trưa thứ Hai có ba hành khách. Oliver để sẵn ba chiếc đệm khô trên đò tối, viết số 3 lên bảng, rồi về nhà đi ngủ sớm.

Có đúng một cậu học việc tới. Cậu này được dạy dỗ tử tế, không muốn làm ai phật ý, nên ngồi luôn lên cả ba chiếc đệm chồng lên nhau, tay ôm chặt cột buồm.

| | Hai | Ba | Tư | Năm | Sáu | Bảy | CN |
|---|---:|---:|---:|---:|---:|---:|---:|
| Trưa | 3 | 2 | 1 | 0 | 1 | 2 | 2 |
| Tối | 1 | 2 | 2 | 1 | 1 | 0 | 1 |

Trong tuần ấy có hai ngày hai con số bằng nhau. Xác suất để chúng bằng nhau là bao nhiêu? Bảng xác suất ở trên chưa trả lời được. Còn phải biết buổi trưa và buổi tối có liên quan gì với nhau. Người lái đò giả thiết là không. Bà thợ giặt không biết ông thợ bánh rút được lá nào. Vậy trung bình một phần tám số ngày có buổi trưa không ai đến, và trong *những ngày ấy* cũng chỉ một phần tám có buổi tối không ai đến. Vì thế hai việc độc lập thì được nhân xác suất: "0 và 0" có xác suất $\tfrac18\cdot\tfrac18=\tfrac1{64}$, "1 và 1" có xác suất $\tfrac38\cdot\tfrac38=\tfrac9{64}$, hai trường hợp còn lại cũng tính như vậy:

$$\tfrac1{64}+\tfrac9{64}+\tfrac9{64}+\tfrac1{64}=\tfrac{20}{64}=\tfrac5{16}$$

![Hình 4. Tất cả 64 cặp gồm một câu chuyện buổi trưa và một lá bài buổi tối. Hai con số chỉ bằng nhau ở 20 ô xanh.](figs/04-vi.svg)

Vậy trưa và tối ra cùng một số với xác suất 5 phần 16. Khả năng ra hai số khác nhau cao hơn, tuy hai bảng khớp nhau ở mọi chỗ.

## Hành khách và đệm trống

Còn chuyện lạ hơn nữa. Trên đò có đúng ba chiếc đệm. Nếu có $X$ hành khách thì còn $3-X$ chiếc đệm trống. Số đệm trống có phân phối thế nào?

Không ai đến thì trống ba chiếc, xác suất $\tfrac18$. Một người đến thì trống hai: $\tfrac38$. Hai người đến thì trống một: $\tfrac38$. Ba người đến thì không trống chiếc nào: $\tfrac18$. Lần thứ ba, vẫn chiếc kệ ấy.

![Hình 5. Hành khách và đệm trống cộng lại luôn bằng ba. Hai con số có cùng phân phối, và không bao giờ bằng nhau, dù là câu chuyện nào.](figs/05-vi.svg)

Nhưng lần này hai con số *không bao giờ* bằng nhau. Tổng của chúng là 3, nên muốn bằng nhau thì mỗi số phải là một rưỡi. Vậy có những cặp cùng phân phối mà luôn bằng nhau, chẳng hạn $X$ và chính $X$. Có những cặp không bao giờ bằng nhau, và có trưa với tối nằm ở quãng giữa. **Chỉ biết riêng từng phân phối thì chưa biết hai con số đi với nhau ra sao.** Muốn biết phải có một bảng chung, và đó là chuyện của chương 7.

Còn hai lần số hành khách thì có phân phối khác, vì các túi cát của số ấy nằm ở 0, 2, 4 và 6.

## Có cần bà thợ giặt không?

Bây giờ quay lại chiếc hộp trà. Hãy coi chính tám tờ vé là tám câu chuyện, mỗi tờ có xác suất $\tfrac18$. Quy tắc thì ngắn hết mức: đọc số ghi trên vé. Thế là một túi cát đi tới số 0, ba túi tới số 1, ba túi tới số 2 và một túi tới số 3.

![Hình 6. Chiếc hộp cũng là một câu chuyện. Rút một tờ vé, đọc số, và ta được đúng chiếc kệ của chuyến trưa.](figs/06-vi.svg)

Với những tờ vé có khả năng như nhau, ta chép lại được mọi chiếc kệ có khối lượng là phân số. Còn khối lượng như $1/\sqrt2$ thì bao nhiêu vé cũng không khớp. Nhưng không cần vé cũng làm được. Hãy coi chính các chỗ trên kệ là các câu chuyện, khúc kệ nào có bao nhiêu cát thì có bấy nhiêu xác suất, và quy tắc là: đọc số của chỗ ấy. Con số nhận được có phân phối đúng là chiếc kệ này. Còn làm sao rút thật được một chỗ trên một chiếc kệ không có kẽ hở thì truyện 3.7 sẽ trả lời.

Cho nên có thể nói về một phân phối mà không cần biết câu chuyện nào cả. Có những phân phối nổi tiếng mang tên riêng, vài phân phối trong số đó sẽ gặp lại ở chương 5 và chương 6.

Oliver nói đúng một điều: chiếc hộp không biết trưa nay sẽ ra sao. Có khi rút được số 2 mà đến trưa chẳng ai tới. Chiếc hộp chỉ cho mỗi con số ra với đúng xác suất của nó.

## Con đường đã đi

![Hình 7. Từ các câu chuyện tới chiếc kệ, rồi từ chiếc kệ ngược về một con số rút được.](figs/07-vi.svg)

::: {.verse}
**Buổi tập lúc sáu giờ**

| Sáu giờ, đò vẫn còn không,
| Ông đem hai chiếc đệm bông lót ngồi.
| Khách kia chẳng có trên đời,
| Vẫn nghe sang sảng tiếng mời qua sông.
|
| Số hai rút được, vừa xong,
| Trưa nay khách thật có đông hơn nhiều,
| Ít hơn, hay đúng bấy nhiêu?
| Hộp trà im, chẳng nói điều gì thêm.
:::

Với hành khách thì tám tờ vé là đủ. Nhưng chiều đến, người lái đò ngóng một con tàu, mà tàu thì có thể vào bến bất cứ lúc nào, lúc 4 giờ 31 hay muộn hơn một chớp mắt. Một chiếc kệ có vô số chỗ như thế thì phải viết ra làm sao?

## Bí mật toán học

> Cho $X$ là biến ngẫu nhiên trên $\Omega$ với xác suất $\mathbb P$. **Phân phối** của $X$ gán cho mỗi tập hợp số $B$ có thể hỏi đến xác suất
>
> $$\mu_X(B)=\mathbb P(X\in B).$$
>
> $\mu_X$ tuân theo ba quy tắc của xác suất, bây giờ là trên trục số $\mathbb R$.
>
> $X$ và $Y$ **có cùng phân phối** nếu $\mathbb P(X\in B)=\mathbb P(Y\in B)$ với mọi $B$ như thế. Điều này không có nghĩa là $X=Y$, và cũng không cho biết $X$ và $Y$ đi với nhau ra sao.
>
> Mỗi xác suất trên $\mathbb R$ đều là phân phối của một biến ngẫu nhiên: lấy $\Omega=\mathbb R$ với chính xác suất ấy, và $X(\omega)=\omega$, tức là quy tắc "đọc số của chỗ ấy".

Cách đọc các ký hiệu: $\mu$ là chữ Hi Lạp muy, $\mu_X(B)$ là phần cát nằm trong khúc $B$ của chiếc kệ. $\{X\in B\}$ là túi thẻ gồm mọi câu chuyện có con số thuộc $B$. Ba quy tắc ở đây là ba quy tắc của truyện 1.3: không khối lượng nào âm, tất cả cộng lại bằng 1, và các phần rời nhau thì được cộng, dù có vô số phần xếp thành danh sách. Trên kệ các quy tắc ấy đúng vì chúng đã đúng với các câu chuyện: những khúc kệ rời nhau ứng với những túi thẻ rời nhau.

"Những tập hợp có thể hỏi đến" gồm mọi khoảng, và mọi tập hợp có được từ các khoảng bằng cách gộp lại, lấy phần còn thừa, rồi lại làm tiếp như thế, kể cả với một danh sách vô hạn các tập hợp. Sách toán gọi đó là các tập Borel.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Phân phối | Những túi cát trên kệ | Trả lời mọi câu hỏi về con số mà không cần câu chuyện |
| Cùng phân phối | Buổi trưa và buổi tối | Một chiếc hộp dùng cho hai chuyến |
| Không bằng nhau | Cậu học việc ngồi trên ba chiếc đệm | Cùng bảng chưa phải cùng con số |
| Không bao giờ bằng nhau | Hành khách và đệm trống | Thấy rằng hai bảng riêng không nói gì về cả cặp |
| Bảng xác suất nào cũng là phân phối của một biến ngẫu nhiên | Chiếc hộp đựng trà | Tập dượt một việc mà không cần biết câu chuyện |

## Thử nghĩ xem

1. Một con xúc xắc cân đối cho số $X$. Mặt dưới của con xúc xắc ghi $7-X$. Hai con số có cùng phân phối không? Xác suất để chúng bằng nhau là bao nhiêu?
2. Người lái đò đánh mất tờ vé ghi số 0. Bây giờ chiếc hộp có phân phối nào, và vì sao phân phối ấy sai với chuyến trưa?
3. Trưa nào bà thợ giặt cũng đến với xác suất $\tfrac12$, độc lập với mọi trưa khác. Gọi $T$ là số thứ tự của buổi trưa đầu tiên bà đến. Có bao nhiêu cát ở chỗ các số 1, 2, 3 và 4, và bao nhiêu ở tất cả các số từ 5 trở đi?

::: {.answers}
**Lời giải.** 1. Có. Mỗi số từ 1 đến 6 đều có xác suất $\tfrac16$ ở mặt trên, và ở mặt dưới cũng vậy. Chúng không bao giờ bằng nhau, vì $X=7-X$ nghĩa là $X=3\tfrac12$. 2. Còn bảy tờ vé, mỗi tờ có xác suất $\tfrac17$: ở số 1 và số 2 có $\tfrac37$, ở số 3 có $\tfrac17$, ở số 0 không có gì. Ngày không ai đến sẽ chẳng bao giờ được tập. 3. Muốn buổi trưa thứ $n$ là lần đầu, bà phải vắng $n-1$ lần rồi mới đến, nên xác suất là $\tfrac12$ nhân với nhau $n$ lần: $\tfrac12$, $\tfrac14$, $\tfrac18$, $\tfrac1{16}$. Cộng lại được $\tfrac{15}{16}$. Các số từ 5 trở đi còn $\tfrac1{16}$: đó là khi bà vắng bốn trưa liền.
:::

## Ghi chú lịch sử

**Từ đồng xu cong đến kết quả công bằng.** Năm 1951 có một bản tóm tắt ngắn được in ra, ghi lại những cách của John von Neumann để tạo chữ số ngẫu nhiên. Có một cách chỉ cần đồng xu không cân đối. Tung hai lần. Nếu hai lần ra cùng một mặt thì bỏ và tung lại. Nếu ngửa trước sấp sau thì ghi là ngửa, nếu sấp trước ngửa sau thì ghi là sấp. Với đồng xu ra mặt ngửa với xác suất 0,7, và các lần tung độc lập, câu chuyện thứ nhất có xác suất $0{,}7\cdot0{,}3=0{,}21$, câu chuyện thứ hai có $0{,}3\cdot0{,}7=0{,}21$. Cái giá là nhiều lần tung bị bỏ đi: theo von Neumann, hiệu suất của cách này không quá 25 phần trăm so với tung đồng xu thông thường. Hai câu chuyện khác nhau có cùng xác suất, và muốn có kết quả công bằng thì chỉ cần thế.

*Nguồn: J. von Neumann, "Various Techniques Used in Connection With Random Digits", bản tóm tắt của G. E. Forsythe, National Bureau of Standards, Applied Mathematics Series 12, 1951, trang 36 đến 38. Chúng tôi mở một bản in lại, bản này ghi Series 3, ngày 31 tháng 12 năm 2026.*
